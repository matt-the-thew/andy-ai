import os
from pathlib import Path
from typing import Optional, TextIO

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Andy's configuration."""

    # Discord settings
    DISCORD_TOKEN: str = os.getenv("DISCORD_API_TOKEN", "")
    COMMAND_PREFIX: str = "$"
    CASE_INSENSITIVE: bool = True

    # Discord message settings
    MAX_MESSAGE_LENGTH: int = 1900  # Discord limit is 2000, leave buffer
    TYPING_INDICATOR_ENABLED: bool = True

    # OpenAI settings
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    LLM_MODEL: str = "gpt-4o-mini"
    LLM_MAX_RETRIES: int = 3
    LLM_TIMEOUT_SECONDS: int = 30
    LLM_REQUEST_TIMEOUT_SECONDS: float = 30.0

    # Rate limiting
    RATE_LIMIT_ENABLED: bool = True
    # Default limiting is aggressive
    RATE_LIMIT_CALLS_PER_USER_PER_MINUTE: int = 3
    # Default limiting is aggressive
    RATE_LIMIT_CALLS_PER_GUILD_PER_MINUTE: int = 5

    # System prompt
    SYSTEM_PROMPT: str

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[str] = os.getenv("LOG_FILE", "bot.log")

    # Cache settings
    CACHING_ENABLED: bool = True
    CACHE_TTL_SECONDS: int = 3600  # 1 hour

    def __init__(self):
        """Initialize SYSTEM_PROMPT from system_prompt.txt"""
        promptFile: TextIO
        if Path("system_prompt.txt").exists():
            with open("system_prompt.txt", "r", encoding="utf-8") as promptFile:
                self.SYSTEM_PROMPT = promptFile.read()
        else:
            raise AttributeError("System prompt file not found")

    @classmethod
    def validate(cls) -> None:
        """Validate critical environment variables"""
        if not cls.DISCORD_TOKEN:
            raise ValueError("DISCORD_API_TOKEN is unset")
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is unset")

    @classmethod
    def to_dict(cls) -> dict:
        """Export non-sensitive config as dictionary"""
        return {
            "command_prefix": cls.COMMAND_PREFIX,
            "llm_model": cls.LLM_MODEL,
            "max_message_length": cls.MAX_MESSAGE_LENGTH,
            "caching_enabled": cls.CACHING_ENABLED,
            "rate_limiting_enabled": cls.RATE_LIMIT_ENABLED,
        }
