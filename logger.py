import logging
from logging.handlers import RotatingFileHandler

def setup_logger():
    logger = logging.getLogger("app")
    logger.setLevel(logging.DEBUG) #Swap in production to logging.INFO or logging.WARNING to reduce verbosity

    formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(module)s.%(funcName)s:%(lineno)d | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
    )

    #Archivo — rota cuando llega a 5MB, guarda 3 backups
    file_handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=5 * 1024 * 1024,  # 5MB
        backupCount=3,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

   
    #console_handler = logging.StreamHandler()
    #console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    #logger.addHandler(console_handler)

    return logger

logger = setup_logger()