from abc import ABC, abstractmethod
from models.credentials import Credentials
from models.router_config import RouterConfigModel
from models.connection_result import ConnectionResult

class IRouterRepository(ABC):
    """
    Abstrakcyjny interfejs repozytorium do komunikacji z routerem.
    """
    @abstractmethod
    def login(self, config: RouterConfigModel, credentials: Credentials) -> ConnectionResult:
        pass

    @abstractmethod
    def fetch_status(self, config: RouterConfigModel) -> ConnectionResult:
        pass
