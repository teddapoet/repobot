from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    github_token: str
    openai_api_key: str
    environment: str = "development"

    class Config:
        env_file = ".env"

settings = Settings()