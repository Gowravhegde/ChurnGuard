"""
Central configuration for ChurnGuard.

All configurable values live here. Scripts import from this module
instead of hardcoding values. Uses pydantic-settings to support
.env file overrides.
"""

from pathlib import Path
from pydantic_settings import BaseSettings


# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent


class DatabaseSettings(BaseSettings):
    """PostgreSQL connection settings"""
    
    host: str = "localhost"
    port: int = 5432
    user: str = "churnguard"
    password: str = "churnguard_dev"
    database: str = "churnguard"

    @property
    def url(self) -> str:
        return (
            f"postgresql://{self.user}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
        )

    class Config:
        env_prefix = "DB_"


class Settings(BaseSettings):
    """Application-wide settings"""

    # Paths
    data_raw_dir: Path = PROJECT_ROOT / "data" / "raw"
    data_processed_dir: Path = PROJECT_ROOT / "data" / "processed"

    # Kaggle dataset
    kaggle_dataset: str = "olistbr/brazilian-ecommerce"

    # Database
    db: DatabaseSettings = DatabaseSettings()

    # MLflow
    mlflow_tracking_uri: str = "http://localhost:5000"
    mlflow_experiment_name: str = "churnguard"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Singleton instance — import this in your scripts
settings = Settings()
