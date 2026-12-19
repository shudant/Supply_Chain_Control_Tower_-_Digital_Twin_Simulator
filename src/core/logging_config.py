import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def configure_logging(log_dir=None, name="supply_chain"):
    """
    Set up and return a named logger with a rotating file handler
    and a console handler.

    Parameters
    ----------
    log_dir : Path or str, optional
        Directory where application.log is written.
        Defaults to ``logs/`` relative to the current working directory.
    name : str
        Logger name (default: ``"supply_chain"``).
    """
    if log_dir is None:
        log_dir = Path("logs")
    log_dir = Path(log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers when this function is called more than once.
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        log_dir / "application.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )

    console_handler = logging.StreamHandler()

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


# Keep the old name as an alias so any direct calls to setup_logger still work.
setup_logger = configure_logging
