"""Application configuration defaults."""

DEFAULT_TIMEOUT: int = 30
ENABLE_LOGGING: bool = True


def load_config() -> dict:
    """Return configuration as a dictionary."""
    return {"timeout": DEFAULT_TIMEOUT, "logging": ENABLE_LOGGING}
