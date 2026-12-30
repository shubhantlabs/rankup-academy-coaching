"""Application settings, read from environment variables."""

import os


class Config:
    """All RankUp Academy settings in one readable place."""

    APP_NAME = os.getenv("APP_NAME", "RankUp Academy")
    PORT = int(os.getenv("APP_PORT", "5000"))
    DATABASE_PATH = os.getenv("DATABASE_PATH", "database/rankup-academy-coaching.db")
