import os
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass(frozen=True)
class AppConfig:
    """
    Model konfiguracji aplikacji ładowany ze zmiennych środowiskowych.
    """
    router_ip: str
    login_endpoint: str
    status_endpoint: str
    username: str
    password: str
    timeout: int

    @property
    def login_url(self) -> str:
        return f"http://{self.router_ip}{self.login_endpoint}"

    @property
    def status_url(self) -> str:
        return f"http://{self.router_ip}{self.status_endpoint}"

def load_config() -> AppConfig:
    """
    Pobiera i zwraca spreparowany obiekt konfiguracji AppConfig.
    """
    load_dotenv()
    return AppConfig(
        router_ip=os.getenv("ROUTER_IP", "192.168.0.1"),
        login_endpoint=os.getenv("ROUTER_LOGIN_ENDPOINT", "/login.jst"),
        status_endpoint=os.getenv("ROUTER_STATUS_ENDPOINT", "/basicUX.html"),
        username=os.getenv("ROUTER_USERNAME", "admin"),
        password=os.getenv("ROUTER_PASSWORD", "W2402"),
        timeout=int(os.getenv("ROUTER_TIMEOUT", "5"))
    )
