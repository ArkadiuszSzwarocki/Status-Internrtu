from datetime import datetime
import speedtest
from interfaces.i_speed_test_repository import ISpeedTestRepository
from models.speed_test_result import SpeedTestResult
from utils.logger import get_logger

class SpeedtestRepository(ISpeedTestRepository):
    """
    Konkretna implementacja pomiaru prędkości łącza wykorzystująca speedtest-cli.
    """
    def __init__(self) -> None:
        self._logger = get_logger("SpeedtestRepository")

    def measure_speed(self) -> SpeedTestResult:
        now_str = datetime.now().strftime("%H:%M:%S")
        try:
            self._logger.info("Rozpoczynanie wyszukiwania optymalnego serwera pomiarowego Speedtest...")
            st = speedtest.Speedtest(secure=True)
            st.get_best_server()

            self._logger.info("Mierzenie prędkości pobierania (Download - multi-thread)...")
            download_bps = st.download(threads=8)
            download_mbps = download_bps / 1_000_000

            self._logger.info("Mierzenie prędkości wysyłania (Upload - multi-thread)...")
            upload_bps = st.upload(threads=8)
            upload_mbps = upload_bps / 1_000_000

            ping_ms = st.results.ping
            server_info = st.results.server.get("sponsor", "Speedtest Server")

            self._logger.info(f"Pomiar zakończony: DL={download_mbps:.1f} Mbps, UL={upload_mbps:.1f} Mbps, Ping={ping_ms:.0f} ms")

            return SpeedTestResult(
                download_mbps=download_mbps,
                upload_mbps=upload_mbps,
                ping_ms=ping_ms,
                timestamp=now_str,
                server_name=server_info,
                success=True
            )
        except Exception as e:
            self._logger.error(f"Błąd podczas pomiaru prędkości łącza: {e}")
            return SpeedTestResult(
                download_mbps=0.0,
                upload_mbps=0.0,
                ping_ms=0.0,
                timestamp=now_str,
                server_name="Brak",
                success=False,
                error_message=str(e)
            )
