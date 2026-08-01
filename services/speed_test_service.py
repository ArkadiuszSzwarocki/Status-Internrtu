from interfaces.i_speed_test_repository import ISpeedTestRepository
from models.speed_test_result import SpeedTestResult
from utils.logger import get_logger

class SpeedTestService:
    """
    Serwis biznesowy wykonujący test prędkości łącza internetowego.
    """
    def __init__(self, repository: ISpeedTestRepository) -> None:
        self._repository = repository
        self._logger = get_logger("SpeedTestService")

    def run_speed_test(self) -> SpeedTestResult:
        self._logger.info("Zlecono wykonanie pomiaru prędkości łącza...")
        return self._repository.measure_speed()
