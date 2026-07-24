# PROTOCOL.md

## Authentication Workflow
- Login is performed via `POST /login` with fields: `username`, `password`.
- Session cookies (`Set-Cookie`) are returned and must be persisted.
- If session expires, the portal redirects back to `/login`.

## Internal Endpoints
- `/meters/{id}` → Meter detail page (HTML).
- `/meters/{id}/consumption` → Consumption history (HTML table).
- `/hierarchy` → Network hierarchy (nested HTML lists).
- Hidden JSON APIs may exist (inspect XHR requests in DevTools).

## Data Structures
- Meter detail page contains:
  - `<span id="meter-serial">` → Serial number
  - `<td class="status-value">` → Status
- Consumption history is in `<table>` rows with inconsistent date formats.
- Hierarchy data may be nested `<ul>` / `<li>` structures.

## Anomalies & Notes
- Dates sometimes appear as `DD/MM/YYYY` and sometimes `YYYY-MM-DD`.
- Numeric values are strings and require conversion to floats.
- Some meters show `"UNKNOWN"` status when offline.
- Session timeout occurs after ~15 minutes of inactivity.

## Assumptions
- Portal is read-only; no write operations attempted.
- All data can be accessed by a logged-in operator user.
- HTML parsing is required for most endpoints.
