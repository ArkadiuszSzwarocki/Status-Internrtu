from typing import Callable, Any
from utils.logger import get_logger

class RequestLoggingMiddleware:
    """
    Middleware rejestrujący czas wywołania i przebieg operacji.
    """
    def __init__(self) -> None:
        self._logger = get_logger("RequestLoggingMiddleware")

    def execute(self, action_name: str, func: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        self._logger.info(f"==> Rozpoczęcie akcji: {action_name}")
        result = func(*args, **kwargs)
        self._logger.info(f"<== Zakończenie akcji: {action_name}")
        return result
