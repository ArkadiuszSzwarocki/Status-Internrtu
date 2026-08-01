from abc import ABC, abstractmethod
from models.speed_test_result import SpeedTestResult

class ISpeedTestRepository(ABC):
    """
    Abstrakcyjny interfejs repozytorium do wykonywania pomiaru prędkości.
    """
    @abstractmethod
    def measure_speed(self) -> SpeedTestResult:
        pass
