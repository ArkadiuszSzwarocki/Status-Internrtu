from interfaces.i_router_repository import IRouterRepository
from models.router_config import RouterConfigModel
from models.connection_result import ConnectionResult
from utils.logger import get_logger

class StatusService:
    """
    Serwis biznesowy odpowiedzialny za pobieranie statusu urządzenia.
    """
    def __init__(self, repository: IRouterRepository) -> None:
        self._repository = repository
        self._logger = get_logger("StatusService")

    def get_status(self, config: RouterConfigModel) -> ConnectionResult:
        self._logger.info(f"Żądanie pobrania danych statusowych z {config.status_url}...")
        return self._repository.fetch_status(config)
