from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class ConnectionResult:
    """
    Wynik wykonania operacji sieciowej (zalogowanie lub odczyt statusu).
    """
    success: bool
    status_code: Optional[int]
    message: str
    content: Optional[str] = None
