from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class SpeedTestResult:
    """
    Model przechowywania wyników pomiaru prędkości łącza internetowego.
    """
    download_mbps: float
    upload_mbps: float
    ping_ms: float
    timestamp: str
    server_name: str
    success: bool
    error_message: Optional[str] = None

    @property
    def formatted_summary(self) -> str:
        if not self.success:
            return f"Błąd pomiaru: {self.error_message or 'Nieznany błąd'}"
        return f"⬇️ {self.download_mbps:.1f} Mbps | ⬆️ {self.upload_mbps:.1f} Mbps | ⏱️ {self.ping_ms:.0f} ms"
