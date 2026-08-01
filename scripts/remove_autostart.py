import os

def remove_autostart() -> None:
    """
    Usuwa skrypt z autostartu systemu Windows.
    """
    startup_dir = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup")
    vbs_path = os.path.join(startup_dir, "StatusInternrtuTechnicolor.vbs")

    if os.path.exists(vbs_path):
        try:
            os.remove(vbs_path)
            print("[SUKCES] Usunieto aplikacje z Autostartu Windows.")
        except Exception as e:
            print(f"[BLAD] Blad podczas usuwania pliku z autostartu: {e}")
    else:
        print("[INFO] Aplikacja nie znajduje sie w katalogu Autostartu.")

if __name__ == "__main__":
    remove_autostart()
