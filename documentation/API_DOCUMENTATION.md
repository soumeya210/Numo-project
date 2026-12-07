# NUMO - API Documentation

## 1. Introduction

Numo is a multi-creche childcare management platform.
Its REST API is developed using Django REST Framework.

The API provides endpoints for managing children, attendance,
activities, daily reports, meals, naps, announcements,
authorized persons, groups, menus, payments, media and creches.

Authentication is handled by a dedicated Auth Service using JWT.

## 2. Services and Base URLs

### Authentication Service

- Direct URL: http://127.0.0.1:8000
- Login endpoint: POST /api/auth/login/

### Business API Service

- Direct URL: http://127.0.0.1:8001/api/

### Reverse Proxy (Traefik)

- API base URL: http://127.0.0.1:8080/api/
- Login URL: http://127.0.0.1:8080/auth/api/auth/login/

## 3. Authentication

All business API endpoints require a valid JWT access token.

First, the client sends login credentials to:

POST /api/auth/login/

Example request:

```json
{
  "email": "parent@example.com",
  "password": "YOUR_PASSWORD"
}
```

The Auth Service verifies the credentials and returns an access token.

For subsequent API requests, include this HTTP header:

```http
Authorization: Bearer <access_token>
```

The access token is signed using HS256 and expires after 15 minutes.

## 4. API Endpoints

All paths below are relative to:

http://127.0.0.1:8080/api/

| Resource             | Endpoint               | Supported operations          |
| -------------------- | ---------------------- | ----------------------------- |
| Creches              | /creches/              | GET                           |
| Children             | /children/             | GET, POST, PUT, PATCH, DELETE |
| Attendance           | /attendance/           | GET, POST, PUT, PATCH, DELETE |
| Activities           | /activities/           | GET, POST, PUT, PATCH, DELETE |
| Daily Reports        | /daily-reports/        | GET, POST, PUT, PATCH, DELETE |
| Meals                | /meals/                | GET, POST, PUT, PATCH, DELETE |
| Naps                 | /naps/                 | GET, POST, PUT, PATCH, DELETE |
| Announcements        | /announcements/        | GET, POST, PUT, PATCH, DELETE |
| Authorized Persons   | /authorized-persons/   | GET, POST, PUT, PATCH, DELETE |
| Groups               | /groups/               | GET, POST, PUT, PATCH, DELETE |
| Menus                | /menus/                | GET, POST, PUT, PATCH, DELETE |
| Payments             | /payments/             | GET, POST, PUT, PATCH, DELETE |
| Payment Transactions | /payment-transactions/ | GET, POST, PUT, PATCH, DELETE |
| Media                | /media/                | GET, POST, PUT, PATCH, DELETE |
| Absence Requests     | /absence-requests/     | POST                          |

For detail operations on router resources, append the resource identifier.

Example:
GET /children/1/

## 5. User Roles and Permissions

The system defines four roles:

- `parent`
- `educator`
- `admin`
- `system_admin`

### General permission rules

| Permission class                | Read access                           | Write access                  |
| ------------------------------- | ------------------------------------- | ----------------------------- |
| CanManageAuthorizedPersons      | admin, educator, parent, system_admin | admin, parent, system_admin   |
| IsAdminEducatorOrParentReadOnly | admin, educator, parent, system_admin | admin, educator               |
| IsAdminOrEducator               | admin, educator, system_admin         | admin, educator, system_admin |
| IsAdminOrEducatorOrReadOnly     | admin, educator, parent, system_admin | admin, educator               |
| IsAdminOrSystemAdminOrReadOnly  | All four roles                        | admin, system_admin           |
| CanAccessPayments               | admin, system_admin, parent           | admin, system_admin           |

Read operations include GET, HEAD and OPTIONS.

Write operations include POST, PUT, PATCH and DELETE.

### Resource-specific permissions

| Resource             | Permission class                                           |
| -------------------- | ---------------------------------------------------------- |
| Children             | IsAdminOrSystemAdminOrReadOnly                             |
| Attendance           | IsAdminOrEducatorOrReadOnly                                |
| Activities           | IsAdminOrEducator                                          |
| Daily Reports        | IsAdminEducatorOrParentReadOnly                            |
| Meals                | IsAdminEducatorOrParentReadOnly                            |
| Naps                 | IsAdminEducatorOrParentReadOnly                            |
| Announcements        | IsAdminOrSystemAdminOrReadOnly                             |
| Authorized Persons   | CanManageAuthorizedPersons                                 |
| Groups               | IsAdminOrSystemAdminOrReadOnly                             |
| Menus                | IsAdminOrSystemAdminOrReadOnly                             |
| Payments             | CanAccessPayments                                          |
| Payment Transactions | CanAccessPayments                                          |
| Media                | IsAdminEducatorOrParentReadOnly                            |
| Creches              | IsAuthenticated                                            |
| Absence Requests     | IsAuthenticated, with additional role and ownership checks |

Activities are accessible to administrators, educators and system administrators. System administrators have global access, while administrators and educators are restricted to their own crèche.

Payment access is restricted to parents, administrators and system administrators for reading. Only administrators and system administrators can create, update or delete payment records.

## 6. Data Access and Isolation

The API applies additional queryset filtering and ownership checks:

- Parents can access records associated with their own children through the ChildGuardians relationship.
- Administrators and educators are restricted to records belonging to their assigned crèche where applicable.
- Parents can see only the crèches associated with their own children.
- System administrators have global access where the relevant view permits it.
- System administrators can access all activities and crèches.
- Parents and educators only see published announcements.
- Parents can see groups associated with their own children.
- Creation of childcare records checks the child's crèche where applicable.
- Payment records are filtered according to the user's role and child ownership.

## 7. Absence Request Workflow

The absence request endpoint is:

POST /absence-requests/

Example request:

```json
{
  "child_id": 1,
  "absence_date": "2026-11-27",
  "parent_email": "parent@example.com"
}
```

The API performs the following steps:

1. Validates the required fields and date format.
2. Checks that the child exists.
3. Verifies the parent's guardian relationship, or checks staff creche access.
4. Sends the task to the Celery worker through RabbitMQ.
5. Returns HTTP 202 Accepted with a task identifier.

Example response:

```json
{
  "message": "Absence request sent for background processing.",
  "task_id": "example-task-id",
  "child_id": 1,
  "absence_date": "2026-11-27",
  "status": "queued"
}
```

The current worker simulates notification processing by logging the request.
It does not currently send a real email or persist an absence record.

## 8. HTTP Status Codes

| Status                    | Meaning                                         |
| ------------------------- | ----------------------------------------------- |
| 200 OK                    | Request completed successfully                  |
| 201 Created               | Resource created successfully                   |
| 202 Accepted              | Absence task accepted for background processing |
| 400 Bad Request           | Invalid or missing request data                 |
| 403 Forbidden             | User is not allowed to perform the operation    |
| 404 Not Found             | Requested resource does not exist               |
| 500 Internal Server Error | Unexpected server error                         |

Unauthenticated requests are rejected by the API.

## 9. Security Considerations

- Business endpoints require JWT authentication.
- JWT tokens have a limited lifetime.
- Role-based permissions control access to resources.
- Parent-child relationships are checked before accessing protected child records.
- Creche ownership is checked for relevant operations.
- Secret keys and database credentials must be stored in environment variables and must not be committed to Git.

## 10. Known Limitations

The current absence request endpoint requires `parent_email` in the request body, even for parents whose email address is already available in the JWT token.

The worker currently simulates notification processing by logging the request. It does not send a real email or persist an absence record.

## 11. Conclusion

The Numo Business API provides REST endpoints for the main childcare management features.
It uses JWT authentication, role-based permissions and creche/child ownership checks.
RabbitMQ and Celery support asynchronous processing of absence requests.
