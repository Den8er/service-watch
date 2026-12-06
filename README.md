# Service health

[English](README.md) · [Русский](README.ru.md) · [Open live demo](https://den8er.github.io/service-watch/?lang=en)

Follow a checkout outage from the first failed probe to recovery. A persistent monitor keeps the incident history.

[![Service health](docs/preview.png)](https://den8er.github.io/service-watch/?lang=en)

## Replay an outage

From the repository root, use Python 3.11. Create an environment with `python -m venv .venv`. Activate it using `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m pytest -q
```

For a live local exercise run `docker compose up -d`, `docker compose stop target`, wait for two probes, then `docker compose start target`. Read `docker compose logs monitor` and finish with `docker compose down`. Or run `python watch.py http://127.0.0.1:8000` against your own local HTTP server. Use one monitor per target and database.

## How it works

`watch.py` sends a real HTTP request every five seconds. Two consecutive failures open an incident dated from the first failure. The next success closes it. Each probe and incident update share a SQLite transaction. `demo.py` replays sample observations with a fixed clock. The public page shows that replay.

The `docs/` directory contains the static case study with sample results. Use the Python entry point above to work with your own inputs.

Denis Matskov · Data Scientist & AI Trainer · [Portfolio](https://den8er.github.io/Den8er/?lang=en)
