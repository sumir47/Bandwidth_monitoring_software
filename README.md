# Red Shield Bandwidth Monitor

Real-time Flask bandwidth monitor that continuously measures client-to-server download and upload speeds (Mbps) with a live HTML5 canvas chart.

## Features

- **Continuous Speed Monitoring:** Runs sequential download (`4 MiB`) and upload (`2 MiB`) throughput tests every 2 seconds until stopped.
- **Live Canvas Graph:** Plots the last 20 download and upload samples (in Mbps) with timestamps, auto-scaling axes, and latest-value badges.
- **Server Identity Detection:** Automatically detects and displays the server's LAN/outbound IP via `/server-info`.
- **Disconnect & Timeout Handling:** Enforces a 5-second request timeout, disables browser caching (`Cache-Control: no-store`), and marks server disconnections on consecutive failures.

## Endpoints (`app.py`)

- `GET /` — Serves the monitoring dashboard (`templates/index.html`).
- `GET /server-info` — Returns JSON with `server_ip` and `server_name`.
- `GET /download` — Streams a `4 MiB` random payload (`test.bin`) for download speed measurement.
- `POST /upload` — Reads streamed upload chunks (`1 MiB` buffer, up to `25 MiB` max request size) and returns `received_bytes` and elapsed `time`.

## Running Locally

```bash
pip install -r req.txt
python app.py
```

Then open `http://<server-ip>:5000` in a browser.
