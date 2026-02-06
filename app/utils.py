from typing import Optional


def normalize(text: Optional[str]) -> str:
    """Normalize text by trimming and converting to lowercase. Handles None."""
    if text is None:
        return ""
    return text.strip().lower()
