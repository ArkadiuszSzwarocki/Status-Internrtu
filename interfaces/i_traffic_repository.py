from abc import ABC, abstractmethod
from models.router_config import RouterConfigModel
from models.traffic_log_result import TrafficLogResult

class ITrafficRepository(ABC):
    """
    Abstrakcyjny interfejs repozytorium zdarzeń i połączeń sieciowych.
    """
    @abstractmethod
    def fetch_traffic_logs(self, config: RouterConfigModel) -> TrafficLogResult:
        pass
