from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "AI Stock Research Assistant"
    app_env: str = "development"
    debug: bool = False
    version:str = "1.0.0"

    gemini_api_key: str
    gemini_model: str

    groq_api_key: str
    groq_model: str

    llm_provider: str = "groq"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()