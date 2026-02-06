# Project Summary: Medical Image Detection

This file explains the purpose, behavior, and importance of each project file. It focuses on project-authored files. Generated artifacts like the virtual environment and Python cache directories are described as groups instead of listing every generated file.

**Root**
- `.env`: Local environment variables (not committed). Controls database URL, API keys, JWT settings, and mock mode.
- `.gitignore`: Git ignore rules for virtual environments, secrets, database files, and build/cache artifacts.
- `medical_ai.db`: Default SQLite database for users and medical history.
- `requirements.txt`: Pinned Python dependencies for the API and tests.
- `README.md`: Setup and usage instructions for the project.
- `PROJECT_SUMMARY.md`: This file.
- `app/`: Main application package (see below).
- `scripts/`: Helper scripts (see below).
- `tests/`: Manual verification scripts (see below).
- `env/`: Local Python virtual environment and installed packages (generated).
- `__pycache__/`: Python bytecode cache generated at runtime.

**app/**
- `app/main.py`: FastAPI app initialization, CORS setup, route inclusion, health and root endpoints, and global exception handler. Creates database tables at startup.
- `app/routers.py`: API endpoints for authentication and medical image analysis. Handles file uploads, JWT-protected routes, and CRUD for history records.
- `app/database.py`: SQLAlchemy engine and session setup, plus the `get_db` dependency for request-scoped DB sessions.
- `app/models.py`: SQLAlchemy ORM models for `User` and `MedicalHistory`.
- `app/schemas.py`: Pydantic request and response models for API validation and serialization.
- `app/auth.py`: Password hashing and JWT creation/verification helpers.
- `app/ai_service.py`: Gemini client configuration and image analysis logic. Supports a mock analyzer when no API key is configured or when mock mode is enabled.
- `app/__init__.py`: Marks the `app` directory as a Python package.
- `app/core/config.py`: Loads `.env` and defines strongly typed settings used across the app.
- `app/__pycache__/`: Python bytecode cache for the `app` package.
- `app/core/__pycache__/`: Python bytecode cache for the `app.core` package.

**scripts/**
- `scripts/import_test.py`: Quick sanity check that the FastAPI app imports without errors.

**tests/**
- `tests/verify_auth_and_history.py`: Ad-hoc script that registers a user, logs in, and calls the history endpoint against a running server.

**env/**
- `env/pyvenv.cfg`: Virtual environment metadata (Python version and base interpreter path).
- `env/`: Contains the virtual environment executables and installed packages. This is generated and should not be edited manually.

**Generated Caches**
- `__pycache__/`: Python bytecode caches in the project root.
- `app/__pycache__/` and `app/core/__pycache__/`: Python bytecode caches for the application packages.
