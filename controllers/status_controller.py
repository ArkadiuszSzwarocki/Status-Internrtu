from typing import Optional
from config.settings import AppConfig
from models.credentials import Credentials
from models.router_config import RouterConfigModel
from services.auth_service import AuthService
from services.status_service import StatusService
from hooks.use_router_connection import RouterConnectionHook
from utils.logger import get_logger

class StatusController:
    """
    Kontroler orkiestrujący uwierzytelnianie i pobieranie statusu urządzenia.
    """
    def __init__(
        self,
        auth_service: AuthService,
        status_service: StatusService,
        connection_hook: RouterConnectionHook
    ) -> None:
        self._auth_service = auth_service
        self._status_service = status_service
        self._connection_hook = connection_hook
        self._logger = get_logger("StatusController")

    def check_connection(self, config: AppConfig) -> Optional[str]:
        router_config = RouterConfigModel(
            router_ip=config.router_ip,
            login_url=config.login_url,
            status_url=config.status_url,
            timeout=config.timeout
        )
        credentials = Credentials(
            username=config.username,
            password=config.password
        )

        login_result = self._auth_service.authenticate(router_config, credentials)
        success, _ = self._connection_hook.handle_result(login_result)
        if not success:
            return None

        status_result = self._status_service.get_status(router_config)
        status_success, _ = self._connection_hook.handle_result(status_result)
        if not status_success:
            return None

        self._logger.info("Sukces! Zalogowano pomyślnie do panelu Technicolor CGA2121.")
        return status_result.content
