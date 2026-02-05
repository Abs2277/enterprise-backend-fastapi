from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Enterprise Backend API"
    env: str = "development"
    database_url: str

    class Config:
        env_file = ".env"

settings = Settings()