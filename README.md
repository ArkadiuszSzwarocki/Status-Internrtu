# Status-Internrtu: Technicolor CGA2121 Router Status Monitor

Zautomatyzowany monitor statusu dla routera Technicolor CGA2121 zaimplementowany zgodnie z zasadami **Clean Architecture** i regułami **SOLID**.

## Wymagania
- Python 3.10+
- Pakiety zawarte w `requirements.txt` (`requests`, `python-dotenv`)

## Instalacja i uruchomienie

1. Zainstaluj zależności:
   ```bash
   pip install -r requirements.txt
   ```
2. Skonfiguruj plik `.env` (na bazie `.env.example`).
3. Uruchom skrypt monitorujący:
   ```bash
   python scripts/run_monitor.py
   ```
4. Uruchom testy jednostkowe:
   ```bash
   python -m unittest discover -s tests
   ```

## Architektura
Szczegółową dokumentację architektury znajdziesz w pliku [`docs/README.md`](docs/README.md).