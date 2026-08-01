from dataclasses import dataclass, field
from typing import Optional, List
from models.speed_test_result import SpeedTestResult
from models.connected_device import ConnectedDevice

@dataclass
class TrayStatus:
    """
    Model stanu aplikacji w zasobniku systemowym.
    """
    is_connected: bool
    last_check_time: str
    message: str
    content_length: Optional[int] = None
    speed_result: Optional[SpeedTestResult] = None
    connected_devices: List[ConnectedDevice] = field(default_factory=list)

    @property
    def tooltip_text(self) -> str:
        status_str = "Połączono" if self.is_connected else "Błąd połączenia"
        base_text = f"Technicolor CGA2121: {status_str}\nUrządzenia: {len(self.connected_devices)} | {self.last_check_time}"
        if self.speed_result and self.speed_result.success:
            speed_text = f"\nDL {self.speed_result.download_mbps:.1f}M | UL {self.speed_result.upload_mbps:.1f}M | {self.speed_result.ping_ms:.0f}ms"
            full_text = base_text + speed_text
        else:
            full_text = base_text

        # Twardy limit Win32 API dla tooltupa w pystray (maksymalnie 125 znaków)
        if len(full_text) > 125:
            return full_text[:122] + "..."
        return full_text
