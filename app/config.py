from dataclasses import dataclass

@dataclass
class Config:
    CLIENT_TIMEOUT: int = 60
    QDRANT_HOST: str = "qdrant"
    QDRANT_PORT: int = 6333

config = Config()