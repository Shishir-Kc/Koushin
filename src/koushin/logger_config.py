import logging
import os
from pathlib import Path

DEBUG = False


def setup_logger(name: str):
    # from config.config import cretate_logger_file
    """
     It will create a LOG dir under root project
     make sure to add it in .gitignore

    This function will set up logger

       ARGS:

        name -> logger name


    """
    current_path = Path.cwd()
    log_path = current_path / "LOG"
    os.makedirs(log_path, exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel("DEBUG")
    if not logger.handlers:
        formatter = logging.Formatter(
            "| %(asctime)s | %(levelname)s | %(name)s | %(message)s |"
        )
        file_path = log_path
        file_handler = logging.FileHandler(file_path / "koushin.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        if DEBUG:
            stream_handler = logging.StreamHandler()
            stream_handler.setFormatter(formatter)
            logger.addHandler(stream_handler)

    logger.propagate = False
    return logger
