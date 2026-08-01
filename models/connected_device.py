from dataclasses import dataclass

@dataclass(frozen=True)
class ConnectedDevice:
    """
    Model pojedynczego urządzenia podłączonego do routera.
    """
    name: str
    ip_address: str
    mac_address: str
    interface_type: str = "LAN / Wi-Fi"
    is_active: bool = True

    @property
    def display_label(self) -> str:
        return f"{self.name} ({self.ip_address})"
