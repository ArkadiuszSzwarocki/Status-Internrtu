# Instrukcja Obsługi Aplikacji w Zasobniku Systemowym Windows (System Tray)

Monitor połączenia Technicolor CGA2121 umożliwia ciągłe śledzenie statusu routera w tle, umieszczając dynamiczną ikonę obok zegarka w systemie Windows.

## Uruchomienie

Aby uruchomić monitor w zasobniku systemowym:
```powershell
python scripts/run_tray.py
```

## Oznaczenia Ikony

- 🟢 **Zielona ikona z literą 'T'**: Połączenie z routerem aktywne, zalogowano i odczytano status.
- 🔴 **Czerwona ikona z literą 'T'**: Brak połączenia lub błąd autoryzacji z routerem.

## Funkcje Menu Kontekstowego (Prawy Przycisk Myszy)

- **Status: Połączono / Błąd**: Informacja o aktualnym stanie oraz dokładnym czasie ostatniej weryfikacji.
- **Sprawdź status teraz**: Natychmiastowe wymuszenie weryfikacji połączenia z routerem.
- **Wyjdź**: Bezpieczne zatrzymanie pętli monitora i zamknięcie aplikacji.
