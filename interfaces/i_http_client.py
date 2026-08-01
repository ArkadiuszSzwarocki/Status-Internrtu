from abc import ABC, abstractmethod
from typing import Optional, Dict

class IHttpClient(ABC):
    """
    Abstrakcyjny interfejs klienta HTTP.
    """
    @abstractmethod
    def post(self, url: str, data: Dict[str, str], headers: Dict[str, str], timeout: int) -> tuple[int, Optional[str]]:
        pass

    @abstractmethod
    def get(self, url: str, headers: Dict[str, str], timeout: int) -> tuple[int, Optional[str]]:
        pass
