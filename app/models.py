from dataclasses import dataclass, field
from typing import Any, Dict


@dataclass
class Record:
    id: int
    data: Dict[str, Any] = field(default_factory=dict)
