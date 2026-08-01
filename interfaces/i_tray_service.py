from abc import ABC, abstractmethod
from models.tray_status import TrayStatus

class ITrayService(ABC):
    """
    Interfejs usługi zarządzającej ikoną w zasobniku systemowym.
    """
    @abstractmethod
    def update_status(self, status: TrayStatus) -> None:
        pass

    @abstractmethod
    def show_notification(self, title: str, message: str) -> None:
        pass

    @abstractmethod
    def run(self) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass
