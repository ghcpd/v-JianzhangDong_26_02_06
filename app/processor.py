from app.models import Record
from app.utils import normalize


def process_records(records: list[Record]) -> list[Record]:
    """Process a list of records by normalizing their values."""
    processed = []
    for r in records:
        processed.append(
            Record(r.record_id, {"value": normalize(r.data.get("value", ""))})
        )
    return processed
