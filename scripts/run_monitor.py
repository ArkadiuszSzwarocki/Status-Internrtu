import sys
import os

# Dodanie katalogu głównego projektu do sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import load_config
from utils.http_session_factory import HttpSessionFactory
from repositories.technicolor_repository import TechnicolorRepository
from services.auth_service import AuthService
from services.status_service import StatusService
from hooks.use_router_connection import RouterConnectionHook
from controllers.status_controller import StatusController
from utils.logger import get_logger

def main() -> None:
    logger = get_logger("MainScript")
    logger.info("Uruchamianie monitora połączenia z routerem Technicolor CGA2121...")

    config = load_config()
    session = HttpSessionFactory.create_session()
    
    repository = TechnicolorRepository(session=session)
    auth_service = AuthService(repository=repository)
    status_service = StatusService(repository=repository)
    connection_hook = RouterConnectionHook()

    controller = StatusController(
        auth_service=auth_service,
        status_service=status_service,
        connection_hook=connection_hook
    )

    html_content = controller.check_connection(config)

    if html_content:
        logger.info(f"Pobrano zawartość HTML (długość: {len(html_content)} znaków).")
    else:
        logger.error("Nie udało się pobrać statusu routera.")

if __name__ == "__main__":
    main()
