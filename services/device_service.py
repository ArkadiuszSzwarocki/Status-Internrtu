from interfaces.i_device_repository import IDeviceRepository
from models.router_config import RouterConfigModel
from models.device_list_result import DeviceListResult
from utils.logger import get_logger

class DeviceService:
    """
    Serwis biznesowy przetwarzający urządzenia podłączone do routera.
    """
    def __init__(self, repository: IDeviceRepository) -> None:
        self._repository = repository
        self._logger = get_logger("DeviceService")

    def get_connected_devices(self, config: RouterConfigModel) -> DeviceListResult:
        self._logger.info("Pobieranie listy urządzeń połączonych z routerem Technicolor...")
        return self._repository.fetch_devices(config)
