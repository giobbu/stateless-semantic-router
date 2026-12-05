from dataclasses import dataclass

@dataclass
class Config:
    CLIENT_TIMEOUT: int = 60

config = Config()