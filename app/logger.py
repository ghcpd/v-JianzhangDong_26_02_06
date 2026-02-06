import logging
from typing import Optional

_logger: Optional[logging.Logger] = None


def get_logger() -> logging.Logger:
    """Return a configured module-level logger."""
    global _logger
    if _logger is None:
        _logger = logging.getLogger("app")
        if not _logger.handlers:
            handler = logging.StreamHandler()
            fmt = "%(asctime)s %(levelname)s %(message)s"
            formatter = logging.Formatter(fmt)
            handler.setFormatter(formatter)
            _logger.addHandler(handler)
        _logger.setLevel(logging.INFO)
    return _logger
