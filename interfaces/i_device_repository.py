from abc import ABC, abstractmethod
from models.router_config import RouterConfigModel
from models.device_list_result import DeviceListResult

class IDeviceRepository(ABC):
    """
    Abstrakcyjny interfejs repozytorium urządzeń sieciowych.
    """
    @abstractmethod
    def fetch_devices(self, config: RouterConfigModel) -> DeviceListResult:
        pass
