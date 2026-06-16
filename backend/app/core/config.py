from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Enterprise RAG Platform"
    API_V1_STR: str = "/api/v1"
    
    # AI Config
    OPENAI_API_KEY: str | None = None
    GOOGLE_API_KEY: str | None = None
    
    # Vector Store
    CHROMA_PERSIST_DIRECTORY: str = "./chroma_db"
    
    # RAG Config
    PARENT_CHUNK_SIZE: int = 2000
    CHILD_CHUNK_SIZE: int = 400
    CHUNK_OVERLAP: int = 50
    
    # Upload Config
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: list = ["pdf", "txt", "md"]
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
