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

    llm_timeout: float = 30.0
    llm_max_retries: int = 3
    llm_temperature: float = 0.2
    llm_max_completion_tokens: int = 1000

    llm_input_price_per_million: float
    llm_output_price_per_million: float

    db_host: str
    db_port: int
    db_name: str
    db_username: str
    db_password: str

    db_pool_size: int = 5
    db_max_overflow: int = 10
    db_pool_timeout: int = 30
    db_pool_recycle: int = 1800

    chat_history_max_tokens: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()