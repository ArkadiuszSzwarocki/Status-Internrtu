# Specyfikacja API Technicolor CGA2121

## Endpointy
- **Login**: `POST http://<ROUTER_IP>/login.jst`
  - Formularz żądania (x-www-form-urlencoded):
    - `username`: Login użytkownika (domyślnie `admin`)
    - `password`: Hasło użytkownika (domyślnie `W2402`)
- **Status**: `GET http://<ROUTER_IP>/basicUX.html`
  - Wymaga aktywnego ciasteczka sesyjnego uzyskanego z powyższego żądania logowania.
