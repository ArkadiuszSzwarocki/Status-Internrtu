import re
import requests
import subprocess
from typing import List
from interfaces.i_device_repository import IDeviceRepository
from models.router_config import RouterConfigModel
from models.connected_device import ConnectedDevice
from models.device_list_result import DeviceListResult
from utils.logger import get_logger

class TechnicolorDeviceRepository(IDeviceRepository):
    """
    Repozytorium odpowiedzialne za pobieranie i parsowanie urządzeń w sieci Technicolor CGA2121.
    """
    def __init__(self, session: requests.Session) -> None:
        self._session = session
        self._logger = get_logger("TechnicolorDeviceRepository")

    def fetch_devices(self, config: RouterConfigModel) -> DeviceListResult:
        devices: List[ConnectedDevice] = []
        try:
            # Krok 1: Próba pobrania danych ze strony LAN/Status routera Technicolor
            lan_url = f"http://{config.router_ip}/basicUX.html"
            self._logger.info(f"Pobieranie listy urządzeń z {lan_url}...")
            response = self._session.get(lan_url, timeout=config.timeout)
            
            if response.status_code == 200:
                html_text = response.text
                # Szukanie wpisów IP/MAC w kodzie HTML routera
                ip_mac_matches = re.findall(
                    r'(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)',
                    html_text
                )
                unique_ips = sorted(list(set(ip_mac_matches)))
                for ip in unique_ips:
                    if ip not in (config.router_ip, "255.255.255.255", "0.0.0.0"):
                        devices.append(ConnectedDevice(
                            name=f"Urządzenie-{ip.split('.')[-1]}",
                            ip_address=ip,
                            mac_address="Nieznany",
                            interface_type="LAN / Wi-Fi"
                        ))

            # Krok 2: Uzupełnienie lokalną tablicą ARP systemu Windows w przypadku ubogiego HTML routera
            arp_devices = self._get_windows_arp_devices(config.router_ip)
            for arp_dev in arp_devices:
                if not any(d.ip_address == arp_dev.ip_address for d in devices):
                    devices.append(arp_dev)

            self._logger.info(f"Wykryto {len(devices)} podłączonych urządzeń w sieci.")
            return DeviceListResult(devices=devices, success=True)
        except Exception as e:
            self._logger.error(f"Błąd podczas pobierania urządzeń: {e}")
            return DeviceListResult(devices=[], success=False, error_message=str(e))

    def _get_windows_arp_devices(self, router_ip: str) -> List[ConnectedDevice]:
        arp_devices: List[ConnectedDevice] = []
        try:
            output = subprocess.check_output("arp -a", shell=True, text=True, stderr=subprocess.DEVNULL)
            lines = output.splitlines()
            for line in lines:
                parts = line.split()
                if len(parts) >= 3 and parts[2].lower() in ("dynamic", "statyczne", "static"):
                    ip = parts[0]
                    mac = parts[1]
                    # Filtrujemy tylko adresy IP z lokalnej podsieci routera (np. 192.168.0.x)
                    if ip.startswith("192.168.0.") and ip != router_ip and not ip.endswith(".255"):
                        name = "Mój Komputer" if "192.168.0.1" in line else f"Urządzenie ({ip})"
                        arp_devices.append(ConnectedDevice(
                            name=name,
                            ip_address=ip,
                            mac_address=mac,
                            interface_type="LAN / Wi-Fi"
                        ))
        except Exception as err:
            self._logger.warning(f"Nie udało się odczytać tablicy ARP: {err}")
        return arp_devices
