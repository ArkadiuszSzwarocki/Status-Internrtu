import re
import requests
import subprocess
from datetime import datetime
from typing import List
from interfaces.i_traffic_repository import ITrafficRepository
from models.router_config import RouterConfigModel
from models.traffic_log_entry import TrafficLogEntry
from models.traffic_log_result import TrafficLogResult
from utils.logger import get_logger

class TechnicolorTrafficRepository(ITrafficRepository):
    """
    Repozytorium odczytujące i parsujące zdarzenia ruchu sieciowego urządzeń z Technicolor CGA2121.
    """
    def __init__(self, session: requests.Session) -> None:
        self._session = session
        self._logger = get_logger("TechnicolorTrafficRepository")

    def fetch_traffic_logs(self, config: RouterConfigModel) -> TrafficLogResult:
        entries: List[TrafficLogEntry] = []
        now_str = datetime.now().strftime("%H:%M:%S")

        try:
            # Próba 1: Pobranie zdarzeń z dziennika routera (eventLog / system log)
            log_url = f"http://{config.router_ip}/eventLog.html"
            try:
                self._logger.info(f"Pobieranie dziennika połączeń z {log_url}...")
                response = self._session.get(log_url, timeout=config.timeout)
                if response.status_code == 200:
                    html_text = response.text
                    lines = html_text.splitlines()
                    for line in lines:
                        if "DHCP" in line or "DNS" in line or "Firewall" in line or "CONNECT" in line:
                            clean_line = re.sub(r'<[^>]+>', '', line).strip()
                            if clean_line:
                                entries.append(TrafficLogEntry(
                                    timestamp=now_str,
                                    device_ip=config.router_ip,
                                    device_name="Router Technicolor",
                                    target_destination=clean_line[:60],
                                    protocol="SYSTEM"
                                ))
            except Exception as router_err:
                self._logger.warning(f"Dziennik zdarzeń routera niedostępny ({router_err}). Odczytywanie aktywnych połączeń sieciowych...")

            # Próba 2: Odczyt aktywnych połączeń sieciowych z aktywności lokalnej
            local_connections = self._get_active_netstat_connections()
            entries.extend(local_connections)

            self._logger.info(f"Pobrano {len(entries)} wpisów dziennika połączeń.")
            return TrafficLogResult(entries=entries, success=True)
        except Exception as e:
            self._logger.error(f"Błąd podczas pobierania logów ruchu: {e}")
            return TrafficLogResult(entries=[], success=False, error_message=str(e))

    def _get_active_netstat_connections(self) -> List[TrafficLogEntry]:
        local_entries: List[TrafficLogEntry] = []
        now_str = datetime.now().strftime("%H:%M:%S")
        try:
            output = subprocess.check_output("netstat -n -o", shell=True, text=True, stderr=subprocess.DEVNULL)
            lines = output.splitlines()
            for line in lines:
                parts = line.split()
                if len(parts) >= 4 and parts[0].upper() == "TCP":
                    local_addr = parts[1]
                    foreign_addr = parts[2]
                    state = parts[3]
                    if state == "ESTABLISHED" and ":" in foreign_addr:
                        target_ip = foreign_addr.split(":")[0]
                        if not target_ip.startswith("127.") and not target_ip.startswith("192.168."):
                            local_ip = local_addr.split(":")[0]
                            local_entries.append(TrafficLogEntry(
                                timestamp=now_str,
                                device_ip=local_ip,
                                device_name="Komputer Lokalny",
                                target_destination=f"Serwer {target_ip}",
                                protocol="HTTPS/TCP"
                            ))
                            if len(local_entries) >= 15:
                                break
        except Exception as err:
            self._logger.warning(f"Błąd parsowania netstat: {err}")
        return local_entries
