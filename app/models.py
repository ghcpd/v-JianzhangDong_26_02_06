class Record:
    """Data record with id and associated data."""

    def __init__(self, record_id: int, data: dict | None = None):
        self.record_id = record_id
        self.data = data if data is not None else {}

    def __repr__(self) -> str:
        return f"Record(record_id={self.record_id}, data={self.data})"

    def update_data(self, new_data: dict) -> None:
        """Update the record's data."""
        self.data = new_data
