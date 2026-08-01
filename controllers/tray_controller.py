import threading
from datetime import datetime
from typing import Optional, List
from config.settings import AppConfig
from controllers.status_controller import StatusController
from models.tray_status import TrayStatus
from models.speed_test_result import SpeedTestResult
from models.connected_device import ConnectedDevice
from models.traffic_log_entry import TrafficLogEntry
from services.speed_test_service import SpeedTestService
from services.device_service import DeviceService
from services.traffic_service import TrafficService
from services.result_window_service import ResultWindowService
from services.tray_service import TrayService
from services.scheduler_service import SchedulerService
from utils.logger import get_logger

class TrayController:
    """
    Kontroler integracji ikony zasobnika systemowego z logiką monitorowania, pomiaru prędkości, urządzeń i dziennika stron.
    """
    def __init__(
        self,
        config: AppConfig,
        status_controller: StatusController,
        speed_test_service: Optional[SpeedTestService] = None,
        device_service: Optional[DeviceService] = None,
        traffic_service: Optional[TrafficService] = None,
        result_window_service: Optional[ResultWindowService] = None,
        check_interval_seconds: int = 60
    ) -> None:
        self._config = config
        self._status_controller = status_controller
        self._speed_test_service = speed_test_service
        self._device_service = device_service
        self._traffic_service = traffic_service
        self._result_window_service = result_window_service or ResultWindowService()
        self._check_interval = check_interval_seconds
        self._logger = get_logger("TrayController")
        self._last_state: Optional[bool] = None
        self._last_speed_result: Optional[SpeedTestResult] = None
        self._current_devices: List[ConnectedDevice] = []
        self._traffic_entries: List[TrafficLogEntry] = []

        self._tray_service = TrayService(
            on_manual_check=self.perform_check,
            on_speed_test=self.trigger_speed_test_async,
            on_show_results=self.show_results_window,
            on_exit=self.on_exit
        )
        self._scheduler_service = SchedulerService(
            interval_seconds=self._check_interval,
            task=self.perform_check
        )

    def perform_check(self) -> None:
        self._logger.info("Wykonywanie sprawdzenia stanu połączenia routera...")
        html_content = self._status_controller.check_connection(self._config)
        now_str = datetime.now().strftime("%H:%M:%S")

        is_connected = html_content is not None

        # Pobranie podłączonych urządzeń oraz logów aktywności
        if is_connected:
            from models.router_config import RouterConfigModel
            rc_model = RouterConfigModel(
                router_ip=self._config.router_ip,
                login_url=self._config.login_url,
                status_url=self._config.status_url,
                timeout=self._config.timeout
            )
            if self._device_service:
                device_res = self._device_service.get_connected_devices(rc_model)
                if device_res.success:
                    self._current_devices = device_res.devices

            if self._traffic_service:
                traffic_res = self._traffic_service.get_traffic_logs(rc_model)
                if traffic_res.success:
                    self._traffic_entries = traffic_res.entries

        status = TrayStatus(
            is_connected=is_connected,
            last_check_time=now_str,
            message="Pobrano status pomyślnie." if is_connected else "Błąd połączenia z routerem.",
            content_length=len(html_content) if html_content else None,
            speed_result=self._last_speed_result,
            connected_devices=self._current_devices
        )

        self._tray_service.update_status(status)

        # Powiadomienie w zasobniku przy zmianie stanu
        if self._last_state is not None and self._last_state != is_connected:
            title = "Technicolor CGA2121"
            msg = "Połączenie z routerem zostało przywrócone." if is_connected else "Brak połączenia z routerem!"
            self._tray_service.show_notification(title, msg)

        self._last_state = is_connected

    def trigger_speed_test_async(self) -> None:
        self._logger.info("Uruchamianie testu prędkości łącza w tle...")
        self._tray_service.show_notification("Speed Test", "Rozpoczęto pomiar prędkości łącza internetowego...")
        threading.Thread(target=self._run_speed_test_worker, daemon=True).start()

    def _run_speed_test_worker(self) -> None:
        if self._speed_test_service is None:
            self._logger.warning("Brak skonfigurowanego serwisu SpeedTestService.")
            return

        result = self._speed_test_service.run_speed_test()
        self._last_speed_result = result
        self.perform_check()
        self.show_results_window()

    def show_results_window(self) -> None:
        self._logger.info("Otwieranie okna z podsumowaniem wyników, urządzeń i logów stron...")
        threading.Thread(
            target=self._result_window_service.show_results_window,
            args=(self._last_speed_result, self._current_devices, self._config.router_ip, self._traffic_entries),
            daemon=True
        ).start()

    def on_exit(self) -> None:
        self._logger.info("Zamykanie kontrolera zasobnika systemowego...")
        self._scheduler_service.stop()

    def run(self) -> None:
        self._scheduler_service.start()
        self._tray_service.run()
