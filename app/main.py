from app.config import load_config
from app.logger import get_logger
from app.models import Record
from app.processor import process_records


def main():
    logger = get_logger()
    config = load_config()
    logger.info("Config loaded: %s", config)

    records = [Record(1, {"value": " Hello "}), Record(2, {"value": "World"})]

    result = process_records(records)

    for r in result:
        print(f"{r.id} {r.data}")
