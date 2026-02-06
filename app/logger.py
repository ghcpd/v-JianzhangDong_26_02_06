import logging

AGG_LOGGER = None  # pylint: disable=invalid-name


def get_logger():
    global AGG_LOGGER  # pylint: disable=global-statement
    if AGG_LOGGER is None:
        AGG_LOGGER = logging.getLogger("app")
        AGG_LOGGER.setLevel(logging.INFO)
    return AGG_LOGGER
