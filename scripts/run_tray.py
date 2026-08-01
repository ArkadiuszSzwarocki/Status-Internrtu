import sys
import os

# Dodanie katalogu głównego projektu do sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import load_config
from utils.http_session_factory import HttpSessionFactory
from repositories.technicolor_repository import TechnicolorRepository
from repositories.speedtest_repository import SpeedtestRepository
from repositories.technicolor_device_repository import TechnicolorDeviceRepository
from repositories.technicolor_traffic_repository import TechnicolorTrafficRepository
from services.auth_service import AuthService
from services.status_service import StatusService
from services.speed_test_service import SpeedTestService
from services.device_service import DeviceService
from services.traffic_service import TrafficService
from services.result_window_service import ResultWindowService
from hooks.use_router_connection import RouterConnectionHook
from controllers.status_controller import StatusController
from controllers.tray_controller import TrayController
from utils.logger import get_logger

def main() -> None:
    logger = get_logger("RunTrayApp")
    logger.info("Uruchamianie aplikacji w zasobniku systemowym Windows (System Tray)...")

    config = load_config()
    session = HttpSessionFactory.create_session()

    router_repository = TechnicolorRepository(session=session)
    speedtest_repository = SpeedtestRepository()
    device_repository = TechnicolorDeviceRepository(session=session)
    traffic_repository = TechnicolorTrafficRepository(session=session)

    auth_service = AuthService(repository=router_repository)
    status_service = StatusService(repository=router_repository)
    speed_test_service = SpeedTestService(repository=speedtest_repository)
    device_service = DeviceService(repository=device_repository)
    traffic_service = TrafficService(repository=traffic_repository)
    result_window_service = ResultWindowService()
    
    connection_hook = RouterConnectionHook()

    status_controller = StatusController(
        auth_service=auth_service,
        status_service=status_service,
        connection_hook=connection_hook
    )

    tray_controller = TrayController(
        config=config,
        status_controller=status_controller,
        speed_test_service=speed_test_service,
        device_service=device_service,
        traffic_service=traffic_service,
        result_window_service=result_window_service,
        check_interval_seconds=60
    )

    tray_controller.run()

if __name__ == "__main__":
    main()
