from interfaces.i_router_repository import IRouterRepository
from models.credentials import Credentials
from models.router_config import RouterConfigModel
from models.connection_result import ConnectionResult
from utils.logger import get_logger

class AuthService:
    """
    Serwis biznesowy odpowiedzialny za autoryzację.
    """
    def __init__(self, repository: IRouterRepository) -> None:
        self._repository = repository
        self._logger = get_logger("AuthService")

    def authenticate(self, config: RouterConfigModel, credentials: Credentials) -> ConnectionResult:
        self._logger.info(f"Rozpoczynanie autoryzacji dla użytkownika '{credentials.username}' na routerze {config.router_ip}...")
        return self._repository.login(config, credentials)
