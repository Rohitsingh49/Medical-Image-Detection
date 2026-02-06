from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

# Try to load .env file if it exists
env_file = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
if os.path.exists(env_file):
    load_dotenv(env_file)


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./medical_ai.db"
    GEMINI_API_KEY: str = ""
    GOOGLE_API_KEY: str = "GOOGLE_API_KEY"

    JWT_SECRET: str = "supersecretkey"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60

    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_REDIRECT_URI: str = ""
    # When true, the image analysis will return a mocked response for local development
    MOCK_ANALYSIS: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "allow"


settings = Settings()
