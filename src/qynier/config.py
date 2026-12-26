import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    telegram_bot_token: str
    openrouter_api_key: str
    openrouter_base_url: str
    openrouter_model: str
    database_path: str

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            telegram_bot_token=_required("TELEGRAM_BOT_TOKEN"),
            openrouter_api_key=_required("OPENROUTER_API_KEY"),
            openrouter_base_url=_required("OPENROUTER_BASE_URL"),
            openrouter_model=_required("OPENROUTER_MODEL"),
            database_path=_required("DATABASE_PATH"),
        )


def _required(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Environment variable {name} is not set")
    return value
