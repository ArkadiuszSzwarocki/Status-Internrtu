import os
import sys

def install_autostart() -> None:
    """
    Dodaje skrypt monitorujący w zasobniku do autostartu systemu Windows (bez widocznego okna konsoli).
    """
    app_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    run_tray_path = os.path.join(app_dir, 'scripts', 'run_tray.py')
    
    startup_dir = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup")
    vbs_path = os.path.join(startup_dir, "StatusInternrtuTechnicolor.vbs")

    vbs_content = f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "pythonw """ & "{run_tray_path}" & """", 0, False
'''

    try:
        with open(vbs_path, "w", encoding="utf-8") as f:
            f.write(vbs_content)
        print("[SUKCES] Aplikacja zostala pomyslnie dodana do Autostartu Windows.")
        print(f"Plik uruchomieniowy: {vbs_path}")
        print("Aplikacja bedzie automatycznie uruchamiac sie obok zegarka przy kazdym wlaczaniu komputera (w tle, bez okna konsoli).")
    except Exception as e:
        print(f"[BLAD] Blad podczas dodawania do autostartu: {e}")

if __name__ == "__main__":
    install_autostart()
