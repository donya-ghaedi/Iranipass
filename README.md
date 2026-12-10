# IraniPass API

## Project overview

IraniPass is an unfinished backend for a service catalogue and account system. The inspected application currently exposes registration and authentication, user profile and user administration, categories, services, and service fields. Its model layer also contains plans, orders, coupons, payments, SMS, reminders, tickets, files, notifications, roles, permissions, and refresh-token records; the existence of these models does not mean their workflows are available in the running API.

This repository is presented as an academic work sample in backend architecture, relational persistence, API construction, and application security. The implementation is evolving and should be assessed as a work in progress.

## Status

| State | Scope |
|---|---|
| Implemented in mounted API | Registration; password and OTP login; password change; token refresh and logout; user profile/administration; category and service CRUD; service-field CRUD. |
| Present but not mounted by `main.py` | Routers for orders, coupons, payments, tickets, files, SMS, roles, plans, notifications. Their models/services exist to varying degrees; they are not currently reachable through the application entry point. |
| Planned / incomplete | Complete workflows for the broader commerce/support model set, production deployment hardening, and a documented migration/operations process. No roadmap file establishes further commitments. |

## Architecture

`main.py` creates the FastAPI application, configures credentialed CORS from settings, imports model modules for mapper registration, and mounts five routers. Feature modules generally separate router (HTTP), schema (Pydantic), service (business logic), repository (persistence), and model (SQLAlchemy) responsibilities. `app/core` holds configuration, security, dependencies, validators, exceptions, logging, and enums; `app/database` defines the declarative base, session, model imports, and seed support.

```mermaid
flowchart LR
  Client --> FastAPI[FastAPI application: main.py]
  FastAPI --> Auth[Auth router/service]
  FastAPI --> Users[Users router/service]
  FastAPI --> Catalog[Categories and services]
  FastAPI --> Fields[Service fields]
  Auth --> Core[Core configuration/security/dependencies]
  Users --> Repo[Feature repositories]
  Catalog --> Repo
  Fields --> Repo
  Auth --> Repo
  Repo --> ORM[SQLAlchemy 2 ORM models]
  ORM --> DB[(Microsoft SQL Server via pyodbc)]
  ORM -. schema evolution .-> Alembic[Alembic migrations]
```

Routers use dependency injection for database sessions and services. A session is created per `get_db` dependency and closed after the request. SQLAlchemy engine enables `pool_pre_ping`; SQL echo is disabled. This layered organization improves testability and makes HTTP concerns easier to distinguish from persistence, although consistency varies between features and several routers are not mounted.

## Database design and Code-First

Models inherit shared `created_at`, `updated_at`, and `is_active` columns from `BaseModel`. Integer identity primary keys and explicit foreign keys encode relationships. Examples include `User.role_id ? roles.id`, `Service.category_id ? categories.id`, `Plan.service_id ? services.id`, `Order.user_id ? users.id`, and `OrderItem.order_id/service_id/plan_id` references. Category uses a nullable self-reference (`parent_id`) for hierarchy. Roles and permissions use a linking table. Refresh-token records reference users and enforce uniqueness of `token_hash`.

```mermaid
erDiagram
  ROLES ||--o{ USERS : assigns
  USERS ||--o{ REFRESH_TOKENS : owns
  CATEGORIES ||--o{ CATEGORIES : parent_of
  CATEGORIES ||--o{ SERVICES : classifies
  SERVICES ||--o{ PLANS : offers
  SERVICES ||--o{ SERVICE_FIELDS : defines
  USERS ||--o{ ORDERS : places
  ORDERS ||--o{ ORDER_ITEMS : contains
  SERVICES ||--o{ ORDER_ITEMS : selected_service
  PLANS ||--o{ ORDER_ITEMS : selected_plan
  ROLES ||--o{ PERMISSION_ROLES : grants
  PERMISSIONS ||--o{ PERMISSION_ROLES : assigned
```

The model declarations are the Code-First representation; Alembic is configured with an environment and migration history. SQL Server connectivity is built as `mssql+pyodbc` from environment settings. Unicode columns are used for human-readable names and descriptions. Unique constraints appear on phone number, category/service names, and refresh-token hashes; foreign keys and non-null declarations provide useful integrity boundaries. The schema includes a JSON column in order items, so the design is not exclusively relational. Further review should verify indexes, delete/update policies, monetary types, and database-enforced business constraints against actual query patterns.

## API

FastAPI publishes OpenAPI documentation from the mounted routes (normally `/docs` and `/openapi.json`). The route table below reflects decorators in routers included by `main.py`; request and response schemas are defined in the corresponding feature modules.

| Method | Path | Purpose / access |
|---|---|---|
| GET | `/` | Liveness-style informational response |
| POST | `/auth/register` | Register; 201, `UserResponse` |
| POST | `/auth/login/password` | Password login; sets authentication cookies |
| POST | `/auth/login/otp/request` | Request OTP |
| POST | `/auth/login/otp/verify` | Verify OTP and sign in |
| POST | `/auth/change-password` | Authenticated password change |
| POST | `/auth/refresh` | Refresh access credentials |
| POST | `/auth/logout` | Revoke/clear authentication session |
| GET | `/users/profile` | Current user's profile |
| PATCH | `/users/profile` | Update own profile; CSRF checked |
| POST | `/users` | Create user; permission and CSRF checked; 201 |
| GET | `/users` | Paginated user listing; permission checked |
| GET | `/users/{user_id}` | Retrieve user; permission checked |
| PATCH | `/users/{user_id}` | Update user; permission and CSRF checked |
| PATCH | `/users/{user_id}/role` | Change role; permission and CSRF checked |
| PATCH | `/users/{user_id}/status` | Change active state; permission and CSRF checked |
| GET | `/categories` | List categories |
| GET | `/categories/{category_id}` | Retrieve category |
| POST | `/categories` | Create; administrator and CSRF required; 201 |
| PATCH | `/categories/{category_id}` | Update; administrator and CSRF required |
| DELETE | `/categories/{category_id}` | Delete/deactivate operation; administrator and CSRF required |
| GET | `/services` | Paginated/filterable service listing |
| GET | `/services/{service_id}` | Retrieve service |
| POST | `/services` | Create; administrator and CSRF required; 201 |
| PATCH | `/services/{service_id}` | Update; administrator and CSRF required |
| DELETE | `/services/{service_id}` | Delete/deactivate operation; administrator and CSRF required |
| GET | `/services/{service_id}/fields` | List service fields |
| POST | `/services/{service_id}/fields` | Create; administrator and CSRF required; 201 |
| PATCH | `/services/{service_id}/fields/{field_id}` | Update; administrator and CSRF required |
| DELETE | `/services/{service_id}/fields/{field_id}` | Delete/deactivate operation; administrator and CSRF required |

Pagination and filters have explicit bounds in relevant routes. Pydantic response models shape several public outputs, and FastAPI supplies request parsing and validation. Error conventions include `HTTPException` status/detail responses, but response behavior and coverage are not uniform across all endpoints. Review of the implementation indicates CSRF dependencies are not attached to every state-changing authentication endpoint; see security limitations below.

## Security architecture

- **Passwords:** `app/core/security.py` hashes passwords with bcrypt and verifies with `bcrypt.checkpw`. Passwords are not stored in plaintext.
- **JWTs:** Access and refresh tokens are signed using configured algorithm/key, carry expiry, `type`, and random `jti` claims. Access-token authentication reads the `access_token` cookie and checks token type, subject, account activity, and active role.
- **Refresh lifecycle:** Refresh JWTs are SHA-256 hashed before storage in `refresh_tokens`; records contain expiry, revocation state/time, and optional IP address. Refresh/logout logic resides in the auth service. A one-way hash limits exposure if token rows leak. The database hash is deterministic for lookup and should be protected by high-entropy token generation.
- **Cookies:** Access and refresh cookies are HttpOnly; refresh cookie path is narrowed to `/auth`. Secure, SameSite, domain, and expiry are configurable. Production settings require secure cookies and a secret of at least 32 characters; SameSite=None is rejected unless Secure is enabled.
- **CSRF:** A separate random CSRF cookie is readable by browser code and compared with `X-CSRF-Token` using `secrets.compare_digest`. Several mutation routes use this dependency. Cookie-based authentication makes CSRF controls important because browsers attach cookies automatically.
- **Authorization:** Admin checks and permission checks are dependency-based. Permission names are validated against a central list; inactive users and roles are rejected.
- **OTP and enumeration:** OTP generation uses `secrets`; SMS verification uses constant-time comparison. OTP request returns the same message for absent/inactive accounts to reduce account enumeration.
- **Validation and configuration:** Pydantic schemas and bounded query parameters validate inputs. Settings come from environment configuration rather than committed application defaults for credentials; `.env.example` contains placeholders only.

These are implemented controls, not a claim of security certification. Areas requiring attention include ensuring CSRF checks cover every cookie-authenticated state-changing route (notably refresh/logout/password-change flows), throttling OTP and login attempts, reviewing refresh-token rotation and revocation behavior, and validating deployment-level TLS, secret storage, CORS origins, and cookie settings.

## Technology stack

`requirements.txt` pins Python package dependencies. The repository's wheelhouse includes CPython 3.14 Windows wheels, but this alone does not establish a supported minimum Python version. Declared versions include FastAPI 0.139.0, SQLAlchemy 2.0.51, Pydantic 2.13.4, Alembic 1.18.5, pyodbc 5.3.0, Uvicorn 0.51.0, python-jose 3.5.0, bcrypt 5.0.0, and pytest 9.1.1. The database target is Microsoft SQL Server through the ODBC driver configured in environment settings (example: ODBC Driver 17).

## Installation and local run

Requirements visible in the repository: Python compatible with the pinned packages, Microsoft SQL Server, and a matching Microsoft ODBC driver. Copy `.env.example` to `.env`, set database connection details and a strong `SECRET_KEY`, then install dependencies and run migrations before starting the server. Do not commit `.env`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
alembic -c alembic/alembic.ini upgrade head
uvicorn main:app --reload
```

The exact database bootstrap and seed requirements should be confirmed from the deployment environment and migration state. The repository includes PowerShell server/autostart helpers, but they are Windows-specific. Use `APP_ENV=production` with secure cookies and HTTPS in a deployment; the example values are for local development.

## Project structure

```text
app/
  core/                 settings, security, dependencies, validation, errors
  database/             SQLAlchemy base, session, model registry, seed
  features/<domain>/    routers, schemas, services, repositories, models
alembic/                migration environment and revision history
docs/                   design notes and database documentation
tests/                  pytest suites for auth, catalog, orders, users, services
main.py                 application construction and mounted routers
requirements.txt        pinned dependencies
```

## Development roadmap

1. Complete and mount intended domain routers only after their workflows and authorization policies are ready.
2. Add integration coverage against SQL Server for migration upgrades, constraints, transaction boundaries, and authentication lifecycle.
3. Standardize response/error schemas, pagination, status codes, and route-level authorization/CSRF policy.
4. Review indexes, uniqueness/case sensitivity, money representation, retention, and deletion semantics with explicit migrations.
5. Document deployment, secret management, observability, rate limiting, and operational recovery.

This roadmap is a set of recommendations based on the current repository review, not a claim that these items are already scheduled.
