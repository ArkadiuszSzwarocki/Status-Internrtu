from typing import Tuple
from models.connection_result import ConnectionResult
from utils.logger import get_logger

class RouterConnectionHook:
    """
    Hook przechwytujący i rejestrujący statusy wyników połączenia.
    """
    def __init__(self) -> None:
        self._logger = get_logger("RouterConnectionHook")

    def handle_result(self, result: ConnectionResult) -> Tuple[bool, str]:
        if result.success:
            self._logger.info(f"Status OK: {result.message}")
        else:
            self._logger.error(f"Status ERROR: {result.message}")
        return result.success, result.message
