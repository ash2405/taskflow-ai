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
  - Add in .env LOG_LEVEL=INFO , LOG_DIR=logs
  - Add into config file also
- Logging Setup (app/core/logging.py)
- Custom Exceptions (app/core/exceptions.py)
- Middleware & Exception Handlers (app/core/middleware.py, app/main.py)
- Add expection code : app/core/expection_hanlders.py
- import middleware and expextion_handler file on app/main.py