# Endpoint GeoMap Dashboard
![Static Badge](https://img.shields.io/badge/Python-3.9%2B-blue)
![Static Badge](https://img.shields.io/badge/geopy-Required-red)
![Static Badge](https://img.shields.io/badge/EDR-SentinelOne-purple)
![Static Badge](https://img.shields.io/badge/EDR-CrowdStrike-orange)
![Static Badge](https://img.shields.io/badge/EDR-Microsoft%20Defender-blue)



Generic, platform-agnostic geographic visualization for endpoint security (EDR/XDR).

## Features
- Works with SentinelOne, CrowdStrike, Defender, Carbon Black, Cortex XDR
- Pure Python backend + static HTML frontend
- GeoJSON-based mapping (Leaflet)
- Cron + systemd automation

## Endpoint GeoMap Structure

```
endpoint-geomap/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── fetch_agents.py
├── geocode.py
├── auto_update.sh
├── index.html
├── agents.json        # generated
├── geo.json           # generated
├── systemd/
    └── endpoint-geomap.service

```

---

### 4) requirements.txt

```txt
requests==2.31.0
pandas==2.2.0
geopy==2.4.1
```

### 5) Paste Code

* `fetch_agents.py` → Generic API fetcher
* `geocode.py` → IP → GeoJSON
* `index.html` → Dashboard UI
* `auto_update.sh` → Automation
* `systemd/endpoint-geomap.service` → Service

### Make Executable

```bash
chmod +x fetch_agents.py geocode.py auto_update.sh
```


### Clone the repo

```bash
git clone https://github.com/ehsidawi/SentinelOne-GeoMap-Dashboard
```

---

## Quick Start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export SECURITY_API_TOKEN=YOUR_TOKEN
python3 fetch_agents.py
python3 geocode.py
python3 -m http.server 8000
```

Open: `http://localhost:8000/index.html`

---

## Files

### fetch_agents.py

Generic API fetcher. Map your platform fields in `extract_agent_data()`.

### geocode.py

IP geolocation → GeoJSON (`geo.json`). Supports multiple providers.

### index.html

Leaflet-based dashboard (filters, search, auto-refresh).

### auto_update.sh

Runs fetch + geocode (cron-friendly).

### systemd/endpoint-geomap.service

Runs static HTTP server on boot.

---

## Automation

```bash
*/5 * * * * /path/endpoint-geomap/auto_update.sh >> update.log 2>&1
```

---

## Security

* Use env vars for tokens
* Add nginx + HTTPS + basic auth
* Restrict network access

See `docs/SECURITY.md`.

---

## Supported Platforms

SentinelOne, CrowdStrike, Microsoft Defender, Carbon Black, Cortex XDR, others.

---

## STEP-BY-STEP EXECUTION

```bash
# 1. Clone / init repo
git clone https://github.com/<ORG>/endpoint-geomap.git
cd endpoint-geomap

# 2. Python env
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Set token
export SECURITY_API_TOKEN=XXX

# 4. Run pipeline
python3 fetch_agents.py
python3 geocode.py

# 5. Serve UI
python3 -m http.server 8000
```

---

## DONE

At this point:

* `agents.json` = normalized endpoint data
* `geo.json` = GeoJSON for map
* `map.html` = live dashboard
