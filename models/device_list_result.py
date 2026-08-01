from dataclasses import dataclass, field
from typing import List, Optional
from models.connected_device import ConnectedDevice

@dataclass(frozen=True)
class DeviceListResult:
    """
    Model zagregowanego wyniku listy podłączonych urządzeń.
    """
    devices: List[ConnectedDevice] = field(default_factory=list)
    success: bool = True
    error_message: Optional[str] = None

    @property
    def count(self) -> int:
        return len(self.devices)
