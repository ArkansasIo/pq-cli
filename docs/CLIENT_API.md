# Auto Battle Client API

The browser app should use the HTTP API as a transport boundary. Keep local/offline mode available when `AUTOBATTLE_API_BASE` is unset.

## Browser client

Load `docs/api-client.js` after the page shell. It exposes `window.AutoBattleAPI`:
- `configure({baseUrl})`
- `register(username,password)`, `login(username,password)`, `logout()`
- `request(path,{method,body})`
- `characters()`, `createCharacter(data)`, `getCharacter(id)`, `grantXP(id,amount)`

The client keeps the bearer token in sessionStorage for the current tab only. Do not store passwords or long-lived refresh tokens in browser storage. Production deployments should use HTTPS, secure HttpOnly cookies or short-lived access tokens, CSRF protection where cookie auth is used, and a real account persistence adapter.

## API

Start with `python -m pqcli.rpg.api.app --host 0.0.0.0 --port 8420`. API endpoints are documented in `pqcli/rpg/api/app.py`. The current in-memory API is a development adapter, not a horizontally scalable production server.
