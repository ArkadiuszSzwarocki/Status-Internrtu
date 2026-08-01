from dataclasses import dataclass

@dataclass(frozen=True)
class Credentials:
    """
    Encja reprezentująca dane uwierzytelniające użytkownika.
    """
    username: str
    password: str
