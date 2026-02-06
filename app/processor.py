from app.models import Record
from app.utils import normalize


def process_records(records: list[Record]) -> list[Record]:
    """Process a list of `Record` objects and normalize their `value` field."""
    processed: list[Record] = []
    for r in records:
        value = normalize(r.data.get("value", ""))
        processed.append(Record(r.id, {"value": value}))
    return processed
