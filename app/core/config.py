from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "TaskFlow AI"
    app_env: str = "local"
    api_v1_prefix:str = "/api/v1"
    database_url: str
    redis_url: str
    log_level:str="INFO"
    log_dir: str = "logs"
    log_json:bool = False
    db_pool_size: int = 10
    db_max_overflow: int = 20
    db_echo: bool = False
    debug: bool = False


    model_config = SettingsConfigDict(env_file=".env" , extra="ignore")


setting = Settings()

# model_config = SettingsConfigDict(env_file=".env", extra="ignore") ka matlab
# env_file=".env"
# Pydantic ko batata hai ki system environment variables ke saath-saath project root ki .env file se bhi values load kare (matching case-insensitive hota hai—e.g. .env mein DATABASE=... ya database=... dono database: str mein map ho jayenge).
# extra="ignore"
# Agar aapki .env file mein koi extra variable hai jo Settings class mein defined nahi hai (jaise SECRET_KEY, DEBUG, ya AWS_REGION), toh error dene ke bajay use chुपचाप ignore kar dega.
# (Agar extra="ignore" nahi lagate, toh Pydantic v2 mein default extra="forbid" hota hai aur .env mein ek bhi extra variable hote hi app crash ho jati.)