from dataclasses import dataclass, field
from typing import List, Optional
from models.traffic_log_entry import TrafficLogEntry

@dataclass(frozen=True)
class TrafficLogResult:
    """
    Model zbioru logów ruchu sieciowego podłączonych urządzeń.
    """
    entries: List[TrafficLogEntry] = field(default_factory=list)
    success: bool = True
    error_message: Optional[str] = None

    @property
    def count(self) -> int:
        return len(self.entries)
