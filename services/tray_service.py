import pystray
from pystray import MenuItem as item
from typing import Callable, Optional, List
from interfaces.i_tray_service import ITrayService
from models.tray_status import TrayStatus
from models.connected_device import ConnectedDevice
from utils.icon_generator import IconGenerator
from utils.logger import get_logger

class TrayService(ITrayService):
    """
    Usługa zarządzająca ikoną w zasobniku systemowym pystray.
    """
    def __init__(
        self,
        on_manual_check: Callable[[], None],
        on_speed_test: Callable[[], None],
        on_show_results: Callable[[], None],
        on_exit: Callable[[], None]
    ) -> None:
        self._on_manual_check = on_manual_check
        self._on_speed_test = on_speed_test
        self._on_show_results = on_show_results
        self._on_exit = on_exit
        self._logger = get_logger("TrayService")
        self._status_text = "Status: Inicjalizacja..."
        self._speed_text = "Prędkość: Brak pomiaru"
        self._devices_text = "Urządzenia w sieci: 0"
        self._connected_devices: List[ConnectedDevice] = []
        self._icon: Optional[pystray.Icon] = None
        self._init_icon()

    def _build_device_menu(self) -> pystray.Menu:
        if not self._connected_devices:
            return pystray.Menu(item("Brak aktywnych urządzeń", None, enabled=False))
        items = []
        for dev in self._connected_devices:
            label = f"• {dev.display_label}"
            items.append(item(label, None, enabled=False))
        return pystray.Menu(*items)

    def _init_icon(self) -> None:
        initial_image = IconGenerator.create_status_icon(is_connected=False)
        menu = pystray.Menu(
            item(lambda text: self._status_text, None, enabled=False),
            item(lambda text: self._speed_text, None, enabled=False),
            item("Podłączone urządzenia", self._build_device_menu()),
            pystray.Menu.SEPARATOR,
            item("Pokaż wyniki i szczegóły 📊", self._on_show_results_clicked),
            item("Sprawdź status routera", self._on_manual_check_clicked),
            item("Zmierz prędkość 🚀", self._on_speed_test_clicked),
            pystray.Menu.SEPARATOR,
            item("Wyjdź", self._on_exit_clicked)
        )
        self._icon = pystray.Icon(
            "TechnicolorMonitor",
            initial_image,
            "Technicolor CGA2121: Inicjalizacja...",
            menu=menu
        )

    def update_status(self, status: TrayStatus) -> None:
        if self._icon is not None:
            new_image = IconGenerator.create_status_icon(is_connected=status.is_connected)
            status_label = "Połączono" if status.is_connected else "Błąd połączenia"
            self._status_text = f"Status: {status_label} ({status.last_check_time})"
            self._connected_devices = status.connected_devices
            self._devices_text = f"Urządzenia w sieci: {len(status.connected_devices)}"

            if status.speed_result and status.speed_result.success:
                res = status.speed_result
                self._speed_text = f"Prędkość: ⬇️{res.download_mbps:.1f}M | ⬆️{res.upload_mbps:.1f}M | ⏱️{res.ping_ms:.0f}ms"
            elif status.speed_result and not status.speed_result.success:
                self._speed_text = "Prędkość: Błąd pomiaru"

            self._icon.image = new_image
            self._icon.title = status.tooltip_text
            self._icon.update_menu()
            self._logger.info(f"Zaktualizowano ikonę zasobnika systemowego: {status_label} ({len(status.connected_devices)} urządzeń)")

    def show_notification(self, title: str, message: str) -> None:
        if self._icon is not None and getattr(self._icon, 'has_notification', False):
            self._icon.notify(message, title)

    def _on_show_results_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        self._logger.info("Wywołanie wyświetlenia okna wyników...")
        self._on_show_results()

    def _on_manual_check_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        self._logger.info("Ręczne wywołanie sprawdzenia statusu z menu kontekstowego...")
        self._on_manual_check()

    def _on_speed_test_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        self._logger.info("Ręczne wywołanie pomiaru prędkości z menu kontekstowego...")
        self._on_speed_test()

    def _on_exit_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        self._logger.info("Zamykanie aplikacji z menu zasobnika...")
        self._on_exit()
        self.stop()

    def run(self) -> None:
        self._logger.info("Uruchamianie pętli ikony zasobnika systemowego...")
        if self._icon is not None:
            self._icon.run()

    def stop(self) -> None:
        if self._icon is not None:
            self._icon.stop()
