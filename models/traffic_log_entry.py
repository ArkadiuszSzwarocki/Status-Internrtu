from dataclasses import dataclass

@dataclass(frozen=True)
class TrafficLogEntry:
    """
    Model reprezentujący pojedyncze połączenie urządzenia ze stroną / adresem docelowym.
    """
    timestamp: str
    device_ip: str
    device_name: str
    target_destination: str
    protocol: str = "HTTPS"

    @property
    def display_line(self) -> str:
        return f"[{self.timestamp}] {self.device_name} ({self.device_ip}) ➔ {self.target_destination} [{self.protocol}]"
