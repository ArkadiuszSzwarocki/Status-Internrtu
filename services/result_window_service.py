import tkinter as tk
from tkinter import ttk
from typing import Optional, List
from interfaces.i_result_view import IResultView
from models.speed_test_result import SpeedTestResult
from models.connected_device import ConnectedDevice
from models.traffic_log_entry import TrafficLogEntry
from utils.logger import get_logger

class ResultWindowService(IResultView):
    """
    Usługa okna GUI z zakładkami: Speed Test, Podłączone Urządzenia oraz Dziennik Połączeń Stron.
    """
    def __init__(self) -> None:
        self._logger = get_logger("ResultWindowService")

    def show_results_window(
        self,
        speed_result: Optional[SpeedTestResult],
        devices: List[ConnectedDevice],
        router_ip: str,
        traffic_entries: Optional[List[TrafficLogEntry]] = None
    ) -> None:
        self._logger.info("Otwieranie okna z wynikami i dziennikiem stron...")
        traffic_entries = traffic_entries or []

        try:
            root = tk.Tk()
            root.title("Status Internetu & Dziennik Stron - Technicolor CGA2121")
            root.geometry("620x520")
            root.resizable(True, True)

            style = ttk.Style()
            style.theme_use('clam')

            # Nagłówek główny
            header_frame = ttk.Frame(root, padding=12)
            header_frame.pack(fill=tk.X)

            ttk.Label(
                header_frame,
                text="🌐 Technicolor CGA2121 - Panel Monitora & Dziennik Stron",
                font=("Segoe UI", 11, "bold")
            ).pack(anchor=tk.W)

            ttk.Label(
                header_frame,
                text=f"Bramka: {router_ip} | Aktywne urządzenia: {len(devices)}",
                font=("Segoe UI", 9)
            ).pack(anchor=tk.W)

            # Zakładki Notebook
            notebook = ttk.Notebook(root)
            notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

            # Zakładka 1: Speed Test & Router
            tab_speed = ttk.Frame(notebook, padding=10)
            notebook.add(tab_speed, text=" 🚀 Speed Test ")

            speed_frame = ttk.LabelFrame(tab_speed, text=" Wyniki Pomiaru Prędkości Łącza ", padding=10)
            speed_frame.pack(fill=tk.BOTH, expand=True, pady=5)

            if speed_result and speed_result.success:
                ttk.Label(speed_frame, text=f"⬇️ Pobieranie (Download):  {speed_result.download_mbps:.1f} Mbps", font=("Segoe UI", 11, "bold"), foreground="#2ecc71").pack(anchor=tk.W, pady=4)
                ttk.Label(speed_frame, text=f"⬆️ Wysyłanie (Upload):       {speed_result.upload_mbps:.1f} Mbps", font=("Segoe UI", 11, "bold"), foreground="#3498db").pack(anchor=tk.W, pady=4)
                ttk.Label(speed_frame, text=f"⏱️ Opóźnienie (Ping):        {speed_result.ping_ms:.0f} ms", font=("Segoe UI", 10)).pack(anchor=tk.W, pady=4)
                ttk.Label(speed_frame, text=f"🕒 Czas: {speed_result.timestamp} (Serwer: {speed_result.server_name})", font=("Segoe UI", 8)).pack(anchor=tk.W, pady=4)
            else:
                ttk.Label(speed_frame, text="Brak aktualnego pomiaru (Uruchom Speed Test z menu ikony).", font=("Segoe UI", 9, "italic")).pack(anchor=tk.W, pady=10)

            # Zakładka 2: Urządzenia
            tab_devices = ttk.Frame(notebook, padding=10)
            notebook.add(tab_devices, text=f" 📱 Urządzenia ({len(devices)}) ")

            tree_dev = ttk.Treeview(tab_devices, columns=("IP", "MAC", "Typ"), show="headings")
            tree_dev.heading("IP", text="Adres IP")
            tree_dev.heading("MAC", text="Adres MAC / Nazwa")
            tree_dev.heading("Typ", text="Połączenie")
            tree_dev.column("IP", width=130)
            tree_dev.column("MAC", width=250)
            tree_dev.column("Typ", width=120)

            if devices:
                for dev in devices:
                    tree_dev.insert("", tk.END, values=(dev.ip_address, dev.mac_address, dev.interface_type))
            else:
                tree_dev.insert("", tk.END, values=(router_ip, "Bramka Domowa", "Gateway"))
            tree_dev.pack(fill=tk.BOTH, expand=True)

            # Zakładka 3: Dziennik Połączeń Stron
            tab_traffic = ttk.Frame(notebook, padding=10)
            notebook.add(tab_traffic, text=f" 🌐 Dziennik Stron ({len(traffic_entries)}) ")

            tree_traffic = ttk.Treeview(tab_traffic, columns=("Czas", "Urządzenie", "Cel", "Protokół"), show="headings")
            tree_traffic.heading("Czas", text="Czas")
            tree_traffic.heading("Urządzenie", text="Urządzenie (IP)")
            tree_traffic.heading("Cel", text="Strona / Adres Docelowy")
            tree_traffic.heading("Protokół", text="Typ")

            tree_traffic.column("Czas", width=80)
            tree_traffic.column("Urządzenie", width=160)
            tree_traffic.column("Cel", width=240)
            tree_traffic.column("Protokół", width=80)

            if traffic_entries:
                for entry in traffic_entries:
                    tree_traffic.insert("", tk.END, values=(entry.timestamp, f"{entry.device_name} ({entry.device_ip})", entry.target_destination, entry.protocol))
            else:
                tree_traffic.insert("", tk.END, values=("-", "Wszystkie urządzenia", "Oczekiwanie na ruch sieciowy...", "SYSTEM"))

            tree_traffic.pack(fill=tk.BOTH, expand=True)

            # Bezpieczna obsługa zamknięcia okna
            def on_close():
                root.quit()
                root.destroy()

            root.protocol("WM_DELETE_WINDOW", on_close)

            # Stopka
            btn_frame = ttk.Frame(root, padding=8)
            btn_frame.pack(fill=tk.X)
            close_btn = ttk.Button(btn_frame, text="Zamknij", command=on_close)
            close_btn.pack(side=tk.RIGHT)

            root.mainloop()
        except Exception as e:
            self._logger.error(f"Błąd podczas wyświetlania okna GUI: {e}")
