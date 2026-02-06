# Medical Image Detection API

FastAPI backend for AI-powered medical image analysis using Google Gemini. It provides JWT-based authentication, image upload and analysis, and history tracking stored in a SQL database.

**Features**
- User registration and login with JWT.
- Upload medical images for AI analysis.
- Save and retrieve analysis history.
- Mock analysis mode for local development without an API key.

**Tech Stack**
- FastAPI + Uvicorn
- SQLAlchemy (SQLite by default)
- Pydantic
- Google Generative AI (Gemini)
- Passlib + python-jose (password hashing and JWT)

**Setup (Windows PowerShell)**
1. Create and activate a virtual environment.
2. Install dependencies.
3. Configure environment variables.
4. Start the API.

```powershell
python -m venv env
env\Scripts\Activate.ps1
pip install -r requirements.txt
```

```env
DATABASE_URL=sqlite:///./medical_ai.db
GOOGLE_API_KEY=your_api_key
JWT_SECRET=change_me
JWT_EXPIRE_MINUTES=60
MOCK_ANALYSIS=true
```

```powershell
uvicorn app.main:app --reload
```

**Key Endpoints**
- `POST /auth/register`
- `POST /auth/login`
- `POST /medical/analyze`
- `GET /medical/history`
- `GET /medical/history/{record_id}`
- `DELETE /medical/history/{record_id}`
- `GET /health`
- `GET /`

**Local Test Script**
Run the server, then execute:

```powershell
python tests\verify_auth_and_history.py
```

**Notes**
- If `MOCK_ANALYSIS` is `true` or `GOOGLE_API_KEY` is not set, the API returns a mocked analysis response.
- The default database file is `medical_ai.db`.
