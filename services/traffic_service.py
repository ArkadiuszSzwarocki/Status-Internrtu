from interfaces.i_traffic_repository import ITrafficRepository
from models.router_config import RouterConfigModel
from models.traffic_log_result import TrafficLogResult
from utils.logger import get_logger

class TrafficService:
    """
    Serwis biznesowy analizujący ruch sieciowy i połączenia ze stronami.
    """
    def __init__(self, repository: ITrafficRepository) -> None:
        self._repository = repository
        self._logger = get_logger("TrafficService")

    def get_traffic_logs(self, config: RouterConfigModel) -> TrafficLogResult:
        self._logger.info("Odczytywanie logów aktywności połączeń urządzeń...")
        return self._repository.fetch_traffic_logs(config)
