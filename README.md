# Project Creating Steps
## SetUp & Installation
### 1. Create project repository and virtual environment
- Create env setup : py -m venv .venv
- Activate env : venv\Scripts\activate
- Create Files and folder :
    - mkdir alembic app\api\v1 app\core app\models app\repositories app\schemas app\services app\workers tests

    - touch app/__init__.py app/api/__init__.py app/api/v1/__init__.py app/api/v1/health.py \
      app/core/__init__.py app/core/config.py app/main.py .env.example .gitignore pyproject.toml
### 2. Dependencies (pyproject.toml)
```py
pyproject.toml modern Python projects (jaise aapka FastAPI + SQLAlchemy + Alembic setup) ki central 
configuration file hai. Pehle jo kaam alag-alag files mein bikhra rehta tha—setup.py, setup.cfg, requirements.txt, 
pytest.ini, .flake8—woh ab ek hi jagah aa jaata hai.

- Project Metadata & Dependencies ([project])
- Build System ([build-system])
- Tooling & Linters Config (Aapke app/ aur tests/ ke liye sabse useful)
- Package Managers / Workflow Config
```
- Add dependecies in pyproject.toml file
- run cmd to install : pip install -e ".[dev]"
- taskflow_ai.egg-info package folder created

### 3. Config, Health Route & App Entry
- .env.example:
- app/core/config.py:
- check health APi : app/api/v1/health.py
- import onto main.py
- update .gitignore:

## Logging & Error Handling
- Update .env.example & app/core/config.py
  - Add in .env LOG_LEVEL=INFO , LOG_DIR=logs, LOG_JSON=false
  - Add into config file also
- Logging Setup (app/core/logging.py)
- Custom Exceptions (app/core/exceptions.py)
- Middleware & Exception Handlers (app/core/middleware.py, app/main.py)
- Add expection code : app/core/expection_hanlders.py
- import middleware and expextion_handler file on app/main.py

## PostgreSQL + Async SQLAlchemy
* Database Pool Config (app/core/config.py & .env.example)
  Pool sizing ko env-driven rakho taaki Docker/workers mein connection exhaustion na ho:
    - DB_POOL_SIZE=10
    - DB_MAX_OVERFLOW=20
    - DB_ECHO=false
* Async Engine, Base & Session (app/db/session.py)
    - Create get_db function for database connection
* Create lifespan to dispose engine  : app/core/lifespan.py
    - Lifespan Engine Disposal (app/main.py)
* Readiness Check (app/api/v1/health.py)

## Multi-Tenant Core Models
* Shared Mixins (app/models/mixins.py)
  - UUIDPrimaryKeyMixin
  - TimestampMixin
  - TenantScopedMixin
* Tenant Model (app/models/tenant.py)
* User Model (app/models/user.py)
* Tenant Membership & RBAC Role (app/models/membership.py)
* Project Model (app/models/project.py)
* Task Model (app/models/task.py)

##  Alembic Migrations
* Initialize Alembic (async template):alembic init -t async alembic
* Configure alembic/env.py:
    - target_metadata = Base.metadata set karein.
    - app.models import karein taaki autogenerate saare tables (tenants, users, tenant_memberships, projects, tasks) aur enums detect kare.
    - sqlalchemy.url ko settings.database_url se override karein (.env / pydantic-settings).
    - config.set_main_option(setting.database_url.replace("%", "%%"))
    - Run cmd:
      - alembic revision --autogenerate -m "create core multi-tenant tables"
      - alembic upgrade head
      - alembic downgrade -1
      - alembic upgrade head
    - alembic check

## Repository Layer + Tenant Guard
* Base Repository (app/repositories/base.py)
* Tenant-Scoped Repository (app/repositories/tenant_base.py)
* Domain Repositories (app/repositories/project.py, app/repositories/task.py, app/repositories/__init__.py)

## Pydantic v2 Schemas
* Create request/response schemas for Auth, Tenant, Project, and Task
  - Common & Pagination (app/schemas/common.py)
  - Tenant Schemas (app/schemas/tenant.py)
  - Project Schemas (app/schemas/project.py)
  - Task Schemas (app/schemas/task.py)

## Password Hashing & JWT Auth Foundations
```py
  * Passlib/Argon2 ya pwdlib / bcrypt se secure password hashing + verification (hash_password, verify_password) — timing-safe aur downgrade-safe.

  * Short-lived Access JWT (sub, tenant_id optional/active, role optional, jti, exp, iat, type="access") aur Refresh JWT (type="refresh", jti, exp) creation & decoding.

  * Auth settings (JWT_SECRET_KEY, JWT_ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, REFRESH_TOKEN_EXPIRE_DAYS) in config.py.

  * Auth DTOs (LoginRequest, RegisterRequest, TokenPair, RefreshRequest, UserRead).
```
* Add Auth Dependencies (pyproject.toml) : in Dependecies Array
  - "pyjwt>=2.9.0",
  - "pwdlib[argon2]>=0.2.0",
  - "email-validator>=2.2.0",
  - pip install -e ".[dev]
* Config Update (app/core/config.py & .env.example)
* Security Helpers (app/core/security.py)
* Auth Schemas (app/schemas/auth.py)
