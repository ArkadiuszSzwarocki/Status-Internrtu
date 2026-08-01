import threading
from typing import Callable
from utils.logger import get_logger

class SchedulerService:
    """
    Usługa uruchamiająca zadania w tle co określony interwał czasowy.
    """
    def __init__(self, interval_seconds: int, task: Callable[[], None]) -> None:
        self._interval = interval_seconds
        self._task = task
        self._stop_event = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._logger = get_logger("SchedulerService")

    def start(self) -> None:
        self._logger.info(f"Uruchamianie harmonogramu odświeżania w tle (interwał: {self._interval}s)...")
        self._thread.start()

    def stop(self) -> None:
        self._logger.info("Zatrzymywanie harmonogramu w tle...")
        self._stop_event.set()

    def _run(self) -> None:
        # Pierwsze natychmiastowe sprawdzenie przy uruchomieniu
        try:
            self._task()
        except Exception as e:
            self._logger.error(f"Błąd podczas pierwszego wykonania zadania: {e}")

        while not self._stop_event.is_set():
            if self._stop_event.wait(timeout=self._interval):
                break
            try:
                self._task()
            except Exception as e:
                self._logger.error(f"Błąd podczas cyklicznego wykonania zadania: {e}")
