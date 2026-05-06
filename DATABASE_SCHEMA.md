# Database Schema — EuroVin Workshop Service

## UML Class Diagram

```mermaid
classDiagram
    class User {
        +UUID id
        +String email
        +String name
        +String surname
        +String passwordHash
        +UserRole role
        +Boolean isApproved
        +String verificationJti
        +DateTime createdAt
        +DateTime updatedAt
        +DateTime deletedAt
        +DateTime emailVerifiedAt
        +DateTime approvedAt
        +DateTime rejectedAt
        +String rejectionReason
    }

    class UserRole {
        <<enumeration>>
        admin
        user
    }

    class BusinessDetails {
        +String companyName
        +String vatNumber
        +String registrationNumber
        +String legalForm
        +String streetAddress
        +String city
        +String postalCode
        +String country
        +String phone
        +DateTime createdAt
        +DateTime updatedAt
    }

    class Station {
        +UUID id
        +String name
        +String description
        +DateTime createdAt
        +DateTime updatedAt
    }

    class Worker {
        +UUID id
        +String name
        +String surname
        +WorkerStatus status
        +Date startedWorkingDate
        +Integer overallExperience
        +DateTime createdAt
        +DateTime updatedAt
    }

    class WorkerStatus {
        <<enumeration>>
        working
        available
        on_break
        off_duty
    }

    class Client {
        +UUID id
        +String fullName
        +String phone
        +String email
        +DateTime createdAt
        +DateTime updatedAt
    }

    class Car {
        +UUID id
        +String vin
        +String make
        +String model
        +Integer year
        +Integer mileage
        +DateTime createdAt
        +DateTime updatedAt
    }

    class Part {
        +UUID id
        +String name
        +String code
        +String description
        +DateTime createdAt
        +DateTime updatedAt
    }

    class ServiceRecord {
        +UUID id
        +Date date
        +Integer odometer
        +DateTime admittedAt
        +DateTime finishedAt
        +Float labourHours
        +JSON codes
        +String notes
        +DateTime createdAt
        +DateTime updatedAt
    }

    %% Enum usage
    User ..> UserRole : uses
    Worker ..> WorkerStatus : uses

    %% User ownership (multi-tenancy)
    User "1" --> "0..1" BusinessDetails : has
    User "1" --> "0..*" Station : owns
    User "1" --> "0..*" Worker : manages
    User "1" --> "0..*" Client : manages
    User "1" --> "0..*" Car : manages
    User "1" --> "0..*" Part : manages
    User "1" --> "0..*" ServiceRecord : owns

    %% Self-referential approval workflow
    User "0..1" --> "0..*" User : approves / rejects

    %% Domain relationships
    Station "1" --> "0..*" Worker : hosts
    Client "1" --> "0..*" Car : owns
    Car "1" --> "0..*" ServiceRecord : receives
    Worker "0..1" --> "0..*" ServiceRecord : performs
    ServiceRecord "0..*" --> "0..*" Part : uses
```

---

## Draw.io XML

Save the block below as `eurovin-schema.drawio` and open with [draw.io](https://www.drawio.com/).

```xml
<mxGraphModel dx="1422" dy="762" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" math="0" shadow="0">
  <root>
    <mxCell id="0" />
    <mxCell id="1" parent="0" />

    <!-- USERS -->
    <mxCell id="users_title" value="users" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="20" y="20" width="280" height="480" as="geometry" />
    </mxCell>
    <mxCell id="u1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="users_title"><mxGeometry y="30" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="u1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u1"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="60" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u2a" value="UK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u2b" value="email: String(255)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u2"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="90" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u3a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u3b" value="name: String(100)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u3"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="120" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u4b" value="surname: String(100)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u4"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="150" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u5b" value="password_hash: String(255)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u5"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="180" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u6b" value="role: Enum(admin,user)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u6"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u7" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="210" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u7a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u7"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u7b" value="is_approved: Boolean" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u7"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u8" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="240" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u8a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u8"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u8b" value="approved_by: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u8"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u9" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="270" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u9a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u9"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u9b" value="rejected_by: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u9"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u10" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="300" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u10a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u10"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u10b" value="email_verified_at: Timestamptz" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u10"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u11" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="330" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u11a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u11"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u11b" value="verification_jti: String(64)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u11"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u12" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="360" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u12a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u12"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u12b" value="deleted_at: Timestamptz" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u12"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u13" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="390" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u13a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u13"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u13b" value="created_at: Timestamptz" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u13"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u14" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="users_title"><mxGeometry y="420" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="u14a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u14"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="u14b" value="updated_at: Timestamptz" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="u14"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- BUSINESS_DETAILS -->
    <mxCell id="bd_title" value="business_details" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="380" y="20" width="280" height="390" as="geometry" />
    </mxCell>
    <mxCell id="bd1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="bd_title"><mxGeometry y="30" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd1a" value="PK,FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="bd1"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd1b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd1"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="60" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd2a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd2"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd2b" value="company_name: String(255)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd2"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="90" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd3a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd3"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd3b" value="vat_number: String(20)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd3"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="120" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd4"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd4b" value="registration_number: String(100)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd4"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="150" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd5"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd5b" value="legal_form: String(50)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd5"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="180" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd6"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd6b" value="street_address: String(255)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd6"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd7" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="210" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd7a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd7"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd7b" value="city: String(100)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd7"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd8" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="240" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd8a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd8"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd8b" value="postal_code: String(20)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd8"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd9" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="270" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd9a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd9"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd9b" value="country: String(2)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd9"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd10" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="300" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd10a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd10"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd10b" value="phone: String(20)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd10"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd11" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="bd_title"><mxGeometry y="330" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="bd11a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd11"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="bd11b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="bd11"><mxGeometry x="60" width="220" height="30" as="geometry"><mxRectangle width="220" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- STATIONS -->
    <mxCell id="st_title" value="stations" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="740" y="20" width="260" height="180" as="geometry" />
    </mxCell>
    <mxCell id="st1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="st_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="st1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="st1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st1"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="st_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="st2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st2"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="st_title"><mxGeometry y="90" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="st3a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st3b" value="name: String(200)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st3"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="st_title"><mxGeometry y="120" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="st4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st4b" value="description: String(500)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st4"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="st_title"><mxGeometry y="150" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="st5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="st5b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="st5"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- WORKERS -->
    <mxCell id="wk_title" value="workers" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="740" y="250" width="260" height="300" as="geometry" />
    </mxCell>
    <mxCell id="wk1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="wk_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="wk1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk1"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk2"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="90" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk3a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk3b" value="station_id: UUID (nullable)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk3"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="120" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk4b" value="name / surname: String" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk4"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="150" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk5b" value="status: Enum(working,available,on_break,off_duty)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk5"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="180" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk6b" value="started_working_date: Date" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk6"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk7" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="210" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk7a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk7"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk7b" value="overall_experience: Integer" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk7"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk8" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="wk_title"><mxGeometry y="240" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="wk8a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk8"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="wk8b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="wk8"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- CLIENTS -->
    <mxCell id="cl_title" value="clients" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="20" y="570" width="260" height="210" as="geometry" />
    </mxCell>
    <mxCell id="cl1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="cl_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="cl1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl1"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="cl_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl2"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="cl_title"><mxGeometry y="90" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl3a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl3b" value="full_name: String(200)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl3"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="cl_title"><mxGeometry y="120" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl4b" value="phone: String(20)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl4"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="cl_title"><mxGeometry y="150" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl5b" value="email: String(255)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl5"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="cl_title"><mxGeometry y="180" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="cl6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="cl6b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="cl6"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- CARS -->
    <mxCell id="ca_title" value="cars" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="380" y="570" width="260" height="300" as="geometry" />
    </mxCell>
    <mxCell id="ca1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="ca_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="ca1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca1"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca2"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="90" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca3a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca3b" value="owner_id: UUID (nullable)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca3"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="120" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca4b" value="vin: String(17)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca4"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="150" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca5b" value="make / model: String" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca5"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="180" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca6b" value="year: Integer" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca6"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca7" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="210" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca7a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca7"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca7b" value="mileage: Integer" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca7"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca8" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="ca_title"><mxGeometry y="240" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="ca8a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca8"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="ca8b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="ca8"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- PARTS -->
    <mxCell id="pa_title" value="parts" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="1080" y="20" width="260" height="210" as="geometry" />
    </mxCell>
    <mxCell id="pa1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="pa_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="pa1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa1"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="pa_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa2"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="pa_title"><mxGeometry y="90" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa3a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa3b" value="name: String(200)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa3"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="pa_title"><mxGeometry y="120" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa4a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa4b" value="code: String(50)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa4"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="pa_title"><mxGeometry y="150" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa5b" value="description: String(500)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa5"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="pa_title"><mxGeometry y="180" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="pa6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="pa6b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="pa6"><mxGeometry x="50" width="210" height="30" as="geometry"><mxRectangle width="210" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- SERVICE_RECORDS -->
    <mxCell id="sr_title" value="service_records" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="740" y="620" width="280" height="390" as="geometry" />
    </mxCell>
    <mxCell id="sr1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="sr_title"><mxGeometry y="30" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr1a" value="PK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="sr1"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr1b" value="id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr1"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="60" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr2a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr2"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr2b" value="user_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr2"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr3" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="90" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr3a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr3"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr3b" value="car_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr3"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr4" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="120" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr4a" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr4"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr4b" value="worker_id: UUID (nullable)" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr4"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr5" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="150" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr5a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr5"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr5b" value="date: Date" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr5"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr6" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="180" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr6a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr6"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr6b" value="odometer: Integer" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr6"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr7" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="210" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr7a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr7"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr7b" value="admitted_at / finished_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr7"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr8" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="240" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr8a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr8"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr8b" value="labour_hours: Float" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr8"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr9" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="270" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr9a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr9"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr9b" value="codes: JSON" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr9"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr10" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="300" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr10a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr10"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr10b" value="notes: String" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr10"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr11" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="sr_title"><mxGeometry y="330" width="280" height="30" as="geometry" /></mxCell>
    <mxCell id="sr11a" value="" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr11"><mxGeometry width="50" height="30" as="geometry"><mxRectangle width="50" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="sr11b" value="created_at / updated_at" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="sr11"><mxGeometry x="50" width="230" height="30" as="geometry"><mxRectangle width="230" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- SERVICE_RECORD_PARTS (junction) -->
    <mxCell id="srp_title" value="service_record_parts" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;fontSize=14;fillColor=#dae8fc;strokeColor=#6c8ebf;" vertex="1" parent="1">
      <mxGeometry x="1080" y="350" width="260" height="120" as="geometry" />
    </mxCell>
    <mxCell id="srp1" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=1;" vertex="1" parent="srp_title"><mxGeometry y="30" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="srp1a" value="PK,FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="srp1"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="srp1b" value="service_record_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="srp1"><mxGeometry x="60" width="200" height="30" as="geometry"><mxRectangle width="200" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="srp2" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;top=0;left=0;right=0;bottom=0;" vertex="1" parent="srp_title"><mxGeometry y="60" width="260" height="30" as="geometry" /></mxCell>
    <mxCell id="srp2a" value="PK,FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;fontStyle=1;overflow=hidden;" vertex="1" parent="srp2"><mxGeometry width="60" height="30" as="geometry"><mxRectangle width="60" height="30" as="alternateBounds" /></mxGeometry></mxCell>
    <mxCell id="srp2b" value="part_id: UUID" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;" vertex="1" parent="srp2"><mxGeometry x="60" width="200" height="30" as="geometry"><mxRectangle width="200" height="30" as="alternateBounds" /></mxGeometry></mxCell>

    <!-- RELATIONSHIPS / EDGES -->
    <mxCell id="e1" value="1" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERzeroToOne;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="bd1" parent="1"><mxGeometry relative="1" as="geometry" /></mxCell>
    <mxCell id="e2" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="st2" parent="1"><mxGeometry relative="1" as="geometry" /></mxCell>
    <mxCell id="e3" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="wk2" parent="1"><mxGeometry relative="1" as="geometry" /></mxCell>
    <mxCell id="e4" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=0;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="cl2" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="-20" y="45" /><mxPoint x="-20" y="585" /></Array></mxGeometry></mxCell>
    <mxCell id="e5" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=0;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="ca2" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="-30" y="45" /><mxPoint x="-30" y="645" /><mxPoint x="370" y="645" /></Array></mxGeometry></mxCell>
    <mxCell id="e6" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="pa2" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="330" y="45" /><mxPoint x="330" y="-20" /><mxPoint x="1060" y="-20" /><mxPoint x="1060" y="75" /></Array></mxGeometry></mxCell>
    <mxCell id="e7" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u1" target="sr2" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="330" y="45" /><mxPoint x="330" y="1100" /><mxPoint x="720" y="1100" /><mxPoint x="720" y="685" /></Array></mxGeometry></mxCell>
    <mxCell id="e8" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=0.5;exitY=1;entryX=0.5;entryY=0;" edge="1" source="st1" target="wk3" parent="1"><mxGeometry relative="1" as="geometry" /></mxCell>
    <mxCell id="e9" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="cl1" target="ca3" parent="1"><mxGeometry relative="1" as="geometry" /></mxCell>
    <mxCell id="e10" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="ca1" target="sr3" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="700" y="585" /><mxPoint x="700" y="710" /></Array></mxGeometry></mxCell>
    <mxCell id="e11" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmandOne;exitX=0.5;exitY=1;entryX=0.5;entryY=0;" edge="1" source="wk1" target="sr4" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="870" y="560" /><mxPoint x="870" y="620" /></Array></mxGeometry></mxCell>
    <mxCell id="e12" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmany;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="sr1" target="srp1" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="1060" y="650" /><mxPoint x="1060" y="365" /></Array></mxGeometry></mxCell>
    <mxCell id="e13" value="" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERmany;exitX=0.5;exitY=1;entryX=0.5;entryY=0;" edge="1" source="pa1" target="srp2" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="1210" y="260" /><mxPoint x="1210" y="350" /></Array></mxGeometry></mxCell>
    <mxCell id="e14" value="approved_by" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERone;curved=1;exitX=0;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u8" target="u1" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="-60" y="270" /><mxPoint x="-60" y="45" /></Array></mxGeometry></mxCell>
    <mxCell id="e15" value="rejected_by" style="edgeStyle=entityRelationEdgeStyle;endArrow=ERmany;startArrow=ERone;curved=1;exitX=0;exitY=0.5;entryX=0;entryY=0.5;" edge="1" source="u9" target="u1" parent="1"><mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="-80" y="285" /><mxPoint x="-80" y="45" /></Array></mxGeometry></mxCell>

  </root>
</mxGraphModel>
```
