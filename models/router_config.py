from dataclasses import dataclass

@dataclass(frozen=True)
class RouterConfigModel:
    """
    Model parametrów połączenia z urządzeniem routera.
    """
    router_ip: str
    login_url: str
    status_url: str
    timeout: int
