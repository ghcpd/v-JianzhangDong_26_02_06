import logging

_logger = None


def get_logger():
    global _logger
    if _logger == None:
        _logger = logging.getLogger("app")
        _logger.setLevel(logging.INFO)
    return _logger
