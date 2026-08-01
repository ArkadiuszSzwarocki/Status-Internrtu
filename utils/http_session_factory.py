import requests

class HttpSessionFactory:
    """
    Fabryka sesji HTTP z obsługą zachowania ciasteczek i stanów.
    """
    @staticmethod
    def create_session() -> requests.Session:
        session = requests.Session()
        session.trust_env = False
        return session

