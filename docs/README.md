# Dokumentacja Architektury Projektu Status-Internrtu

System został zaprojektowany zgodnie z zasadami **Clean Architecture** oraz regułami SOLID.

## Struktura Warstw
- **models**: Definicje obiektów transferu danych (DTO) oraz encji domenowych.
- **interfaces**: Abstrakcyjne kontrakty definiujące komunikację pomiędzy usługami a repozytoriami.
- **repositories**: Konkretne dostawcy danych i połączeń sieciowych z urządzeniem Technicolor CGA2121.
- **services**: Logika biznesowa uwierzytelniania oraz odczytywania statusu.
- **controllers**: Odpowiedzialność za orkiestrację wywołań poszczególnych serwisów.
- **hooks / middleware**: Helpery obsługi zdarzeń logowania i wykonywania akcji.
- **config**: Obsługa konfiguracji i bezpieczne ładowanie danych uwierzytelniających z `.env`.
- **utils**: Narzędzia pomocnicze (strukturalny logger, fabryka sesji HTTP).
- **scripts**: Punkty wejścia do aplikacji.
- **tests**: Testy jednostkowe.
