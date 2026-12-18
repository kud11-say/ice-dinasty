import logging
import os

def setup_logging() -> None:
    os.makedirs("./data/logs", exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("./data/logs/bot.log", encoding="utf-8"),
        ],
    )
