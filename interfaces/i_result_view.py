from abc import ABC, abstractmethod
from typing import Optional, List
from models.speed_test_result import SpeedTestResult
from models.connected_device import ConnectedDevice

class IResultView(ABC):
    """
    Abstrakcyjny interfejs dla widoku graficznego wyników.
    """
    @abstractmethod
    def show_results_window(
        self,
        speed_result: Optional[SpeedTestResult],
        devices: List[ConnectedDevice],
        router_ip: str
    ) -> None:
        pass
