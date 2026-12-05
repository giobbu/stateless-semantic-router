from dataclasses import dataclass

@dataclass
class Config:
    CLIENT_TIMEOUT: int = 300

config = Config()