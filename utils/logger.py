import logging


def get_logger():

    logger = logging.getLogger("HotelBookingAPI")

    if not logger.hasHandlers():

        logger.setLevel(logging.INFO)

        file_handler = logging.FileHandler("logs/api.log")

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger