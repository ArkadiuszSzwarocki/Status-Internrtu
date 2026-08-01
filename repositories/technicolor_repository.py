import requests
from interfaces.i_router_repository import IRouterRepository
from models.credentials import Credentials
from models.router_config import RouterConfigModel
from models.connection_result import ConnectionResult
from utils.logger import get_logger

class TechnicolorRepository(IRouterRepository):
    """
    Konkretne repozytorium odpowiadające za komunikację sieciową z routerem Technicolor CGA2121.
    """
    def __init__(self, session: requests.Session) -> None:
        self._session = session
        self._logger = get_logger("TechnicolorRepository")

    def login(self, config: RouterConfigModel, credentials: Credentials) -> ConnectionResult:
        base_url = f"http://{config.router_ip}/logon.html"
        origin_url = f"http://{config.router_ip}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "pl,en-US;q=0.7,en;q=0.3",
            "Content-Type": "application/x-www-form-urlencoded",
            "Origin": origin_url,
            "Referer": base_url,
            "Connection": "keep-alive"
        }
        payload = {
            "username": credentials.username,
            "password": credentials.password
        }
        try:
            self._logger.info(f"Pobieranie wstępnych ciasteczek sesyjnych z {base_url}...")
            try:
                self._session.get(base_url, headers=headers, timeout=config.timeout)
            except Exception as init_err:
                self._logger.warning(f"Nie udało się pobrać inicjalnej strony głównej: {init_err}")

            self._logger.info(f"Wysyłanie danych logowania do {config.login_url}...")
            try:
                response = self._session.post(
                    config.login_url,
                    data=payload,
                    headers=headers,
                    timeout=config.timeout,
                    allow_redirects=True
                )
            except requests.exceptions.ConnectionError:
                self._logger.info("Router odrzucił standardowy formularz form-data. Próba logowania z ładunkiem JSON (application/json)...")
                json_headers = {**headers, "Content-Type": "application/json"}
                response = self._session.post(
                    config.login_url,
                    json=payload,
                    headers=json_headers,
                    timeout=config.timeout,
                    allow_redirects=True
                )
            if response.status_code in (200, 301, 302, 303, 307, 308):
                return ConnectionResult(
                    success=True,
                    status_code=response.status_code,
                    message="Dane logowania zostały przesłane pomyślnie.",
                    content=response.text
                )
            return ConnectionResult(
                success=False,
                status_code=response.status_code,
                message=f"Błąd logowania. Serwer zwrócił kod HTTP: {response.status_code}"
            )
        except requests.exceptions.ConnectionError as e:
            return ConnectionResult(
                success=False,
                status_code=None,
                message=f"Błąd krytyczny połączenia z {config.router_ip}: {e}"
            )
        except requests.exceptions.Timeout:
            return ConnectionResult(
                success=False,
                status_code=None,
                message="Błąd: Przekroczono czas oczekiwania na odpowiedź od routera."
            )
        except Exception as e:
            return ConnectionResult(
                success=False,
                status_code=None,
                message=f"Wystąpił nieoczekiwany błąd podczas logowania: {e}"
            )

    def fetch_status(self, config: RouterConfigModel) -> ConnectionResult:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Referer": f"http://{config.router_ip}/"
        }
        try:
            self._logger.info(f"Pobieranie strony statusowej z {config.status_url}...")
            response = self._session.get(
                config.status_url,
                headers=headers,
                timeout=config.timeout
            )
            if response.status_code == 200:
                return ConnectionResult(
                    success=True,
                    status_code=response.status_code,
                    message="Pobrano stronę statusową routera.",
                    content=response.text
                )
            return ConnectionResult(
                success=False,
                status_code=response.status_code,
                message=f"Błąd dostępu do strony statusu. Kod HTTP: {response.status_code}"
            )
        except requests.exceptions.ConnectionError as e:
            return ConnectionResult(
                success=False,
                status_code=None,
                message=f"Błąd krytyczny połączenia z {config.router_ip} podczas odczytu statusu: {e}"
            )
        except requests.exceptions.Timeout:
            return ConnectionResult(
                success=False,
                status_code=None,
                message="Błąd: Przekroczono czas oczekiwania na odpowiedź ze strony statusowej."
            )
        except Exception as e:
            return ConnectionResult(
                success=False,
                status_code=None,
                message=f"Wystąpił nieoczekiwany błąd podczas pobierania statusu: {e}"
            )
