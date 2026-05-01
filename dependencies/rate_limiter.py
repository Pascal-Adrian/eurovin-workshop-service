import time
import uuid

from fastapi import Depends, HTTPException, Request, status

from auth.models import User
from auth.dependencies import get_current_user
from redis_client import redis_client
from settings import get_settings

_settings = get_settings()

# Atomic sliding-window rate limiter using a Redis sorted set.
# Returns 1 if the request is allowed, 0 if the limit is exceeded.
_SLIDING_WINDOW_SCRIPT = """
local key    = KEYS[1]
local now    = tonumber(ARGV[1])
local window = tonumber(ARGV[2])
local limit  = tonumber(ARGV[3])
local member = ARGV[4]

redis.call('ZREMRANGEBYSCORE', key, 0, now - window)
local count = redis.call('ZCARD', key)
if count >= limit then
  local oldest = redis.call('ZRANGE', key, 0, 0, 'WITHSCORES')
  if #oldest > 0 then
    return math.ceil(tonumber(oldest[2]) + window - now)
  end
  return math.ceil(window)
end
redis.call('ZADD', key, now, member)
redis.call('EXPIRE', key, math.ceil(window))
return 0
"""


class RateLimiter:
    """
    Reusable rate limiter dependency backed by Redis. Limits by authenticated user ID.
    Uses a sliding window algorithm via a sorted set.

    Usage:
        limiter = RateLimiter(limit=5, window=86400.0, name="resend_verification")

        @router.post("/endpoint", dependencies=[Depends(limiter)])
        async def endpoint(...):
            ...
    """

    def __init__(self, limit: int, window: float, name: str = "default") -> None:
        self.limit = limit
        self.window = window
        self.name = name

    async def __call__(self, current_user: User = Depends(get_current_user)) -> None:
        key = f"rate_limit:{self.name}:{current_user.id}"
        retry_after = await redis_client.eval(
            _SLIDING_WINDOW_SCRIPT,
            1,
            key,
            time.time(),
            self.window,
            self.limit,
            str(uuid.uuid4()),
        )
        if retry_after > 0:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded, try again later",
                headers={"Retry-After": str(retry_after)},
            )


class IPRateLimiter:
    """
    Reusable rate limiter dependency backed by Redis. Limits by client IP address.
    Intended for unauthenticated endpoints such as login.
    Uses a sliding window algorithm via a sorted set.

    Usage:
        limiter = IPRateLimiter(limit=10, window=900.0, name="login")

        @router.post("/endpoint", dependencies=[Depends(limiter)])
        async def endpoint(...):
            ...
    """

    def __init__(self, limit: int, window: float, name: str = "default") -> None:
        self.limit = limit
        self.window = window
        self.name = name

    async def __call__(self, request: Request) -> None:
        if _settings.behind_proxy:
            forwarded_for = request.headers.get("X-Forwarded-For")
            client_ip = (
                forwarded_for.split(",")[0].strip()
                if forwarded_for
                else (request.client.host if request.client else "unknown")
            )
        else:
            client_ip = request.client.host if request.client else "unknown"
        key = f"rate_limit:{self.name}:{client_ip}"
        retry_after = await redis_client.eval(
            _SLIDING_WINDOW_SCRIPT,
            1,
            key,
            time.time(),
            self.window,
            self.limit,
            str(uuid.uuid4()),
        )
        if retry_after > 0:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded, try again later",
                headers={"Retry-After": str(retry_after)},
            )
