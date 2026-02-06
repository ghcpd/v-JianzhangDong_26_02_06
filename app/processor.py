from app.models import Record
from app.utils import normalize


def process_records(records: list[Record]):
    processed = []
    for r in records:
        processed.append(
            Record(r.id, {"value": normalize(r.data.get("value", ""))})
        )
    return processed
