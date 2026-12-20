"""Run settings. Values come from environment variables or a local .env file, so nothing is hard-coded."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _flag(name: str, default: bool) -> bool:
    value = os.getenv(name)
    return default if value is None else value.strip().lower() in ("1", "true", "yes")


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://www.adidas.fi/")
    browser: str = os.getenv("BROWSER", "chrome")            # chrome | firefox
    headless: bool = _flag("HEADLESS", True)
    timeout: int = int(os.getenv("TIMEOUT", "15"))            # seconds for explicit waits
    window_size: str = os.getenv("WINDOW_SIZE", "1920,1080")  # desktop layout: the search box is desktop-only


settings = Settings()
