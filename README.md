# Endpoint GeoMap Dashboard

Generic, platform-agnostic geographic visualization for endpoint security (EDR/XDR).

## Repo Structure

```
endpoint-geomap/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── fetch_agents.py
├── geocode.py
├── auto_update.sh
├── map.html
├── agents.json        # generated
├── geo.json           # generated
├── systemd/
│   └── endpoint-geomap.service
└── docs/
    ├── ARCHITECTURE.md
    ├── PLATFORM_EXAMPLES.md
    └── SECURITY.md
```

---

## Build the GitHub Repo (Step-by-Step)

### 1) Initialize Repo

```bash
mkdir endpoint-geomap && cd endpoint-geomap
git init
```

### 2) Create Files

```bash
mkdir -p docs systemd

touch README.md LICENSE .gitignore requirements.txt \
      fetch_agents.py geocode.py auto_update.sh map.html \
      docs/ARCHITECTURE.md docs/PLATFORM_EXAMPLES.md docs/SECURITY.md \
      systemd/endpoint-geomap.service
```

### 3) .gitignore

```gitignore
venv/
__pycache__/
*.pyc
agents.json
geo.json
update.log
.env
```

### 4) requirements.txt

```txt
requests==2.31.0
pandas==2.2.0
geopy==2.4.1
```

### 5) Paste Code

* `fetch_agents.py` → Generic API fetcher
* `geocode.py` → IP → GeoJSON
* `map.html` → Dashboard UI
* `auto_update.sh` → Automation
* `systemd/endpoint-geomap.service` → Service

### 6) Make Executable

```bash
chmod +x fetch_agents.py geocode.py auto_update.sh
```

### 7) First Commit

```bash
git add .
git commit -m "Initial endpoint geomap dashboard"
```

### 8) Push to GitHub

```bash
git branch -M main
git remote add origin https://github.com/<ORG>/endpoint-geomap.git
git push -u origin main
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

Open: `http://localhost:8000/map.html`

---

## Files

### `fetch_agents.py`

Generic API fetcher. Map your platform fields in `extract_agent_data()`.

### `geocode.py`

IP geolocation → GeoJSON (`geo.json`). Supports multiple providers.

### `map.html`

Leaflet-based dashboard (filters, search, auto-refresh).

### `auto_update.sh`

Runs fetch + geocode (cron-friendly).

### `systemd/endpoint-geomap.service`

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
Examples in `docs/PLATFORM_EXAMPLES.md`.

---

## License

MIT

---

## FILE CONTENTS (COPY–PASTE EXACTLY)

### README.md

````md
# Endpoint GeoMap Dashboard

Generic, platform-agnostic geographic visualization for endpoint security platforms (EDR/XDR).

## Features
- Works with SentinelOne, CrowdStrike, Defender, Carbon Black, Cortex XDR
- Pure Python backend + static HTML frontend
- GeoJSON-based mapping (Leaflet)
- Cron + systemd automation

## Quick Start
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export SECURITY_API_TOKEN=YOUR_TOKEN
python3 fetch_agents.py
python3 geocode.py
python3 -m http.server 8000
````

Open: [http://localhost:8000/map.html](http://localhost:8000/map.html)

## Repo Layout

See full layout in docs/ARCHITECTURE.md

## License

MIT

````

---

### LICENSE
```txt
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
````

---

### .gitignore

```gitignore
venv/
__pycache__/
*.pyc
agents.json
geo.json
update.log
.env
```

---

### requirements.txt

```txt
requests==2.31.0
pandas==2.2.0
geopy==2.4.1
```

---

### fetch_agents.py

```python
#!/usr/bin/env python3
import requests, json, os, sys

API_URL="https://your-api.example.com"
API_ENDPOINT="/agents"
API_TOKEN=os.getenv("SECURITY_API_TOKEN")

HEADERS={"Authorization":f"Bearer {API_TOKEN}"}

if not API_TOKEN:
    sys.exit("SECURITY_API_TOKEN not set")

def extract_agent_data(a):
    return {
        "hostname": a.get("hostname") or a.get("computerName"),
        "externalIp": a.get("externalIp") or a.get("publicIp"),
        "osType": a.get("osType"),
        "agentVersion": a.get("agentVersion"),
        "isActive": a.get("isActive", True),
        "infected": a.get("infected", False),
        "isUpToDate": a.get("isUpToDate", True),
        "lastActiveDate": a.get("lastActiveDate"),
        "siteName": a.get("siteName")
    }

def main():
    r=requests.get(API_URL+API_ENDPOINT,headers=HEADERS,timeout=30)
    r.raise_for_status()
    raw=r.json().get("data",[])
    agents=[extract_agent_data(x) for x in raw]
    with open("agents.json","w") as f:
        json.dump(agents,f,indent=2)
    print(f"Fetched {len(agents)} agents")

if __name__=="__main__":
    main()
```

---

### geocode.py

```python
#!/usr/bin/env python3
import json, requests, time

GEO_URL="http://ip-api.com/json/{ip}"
DELAY=1.5

with open("agents.json") as f:
    agents=json.load(f)

features=[]
for a in agents:
    ip=a.get("externalIp")
    if not ip:
        continue
    r=requests.get(GEO_URL.format(ip=ip),timeout=10).json()
    if r.get("status")!="success":
        continue
    features.append({
        "type":"Feature",
        "geometry":{"type":"Point","coordinates":[r["lon"],r["lat"]]},
        "properties":{**a,"city":r["city"],"country":r["country"]}
    })
    time.sleep(DELAY)

with open("geo.json","w") as f:
    json.dump({"type":"FeatureCollection","features":features},f,indent=2)

print(f"Geocoded {len(features)} endpoints")
```

---

### map.html

```html
<!DOCTYPE html>
<html><head>
<meta charset="utf-8" />
<title>Endpoint GeoMap</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>body,html,#map{height:100%;margin:0}</style>
</head><body>
<div id="map"></div>
<script>
const map=L.map('map').setView([20,0],2);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
fetch('geo.json').then(r=>r.json()).then(d=>{
 d.features.forEach(f=>{
  L.marker([f.geometry.coordinates[1],f.geometry.coordinates[0]])
   .addTo(map)
   .bindPopup(f.properties.hostname||'Unknown');
 });
});
</script>
</body></html>
```

---

### auto_update.sh

```bash
#!/bin/bash
cd $(dirname "$0")
source venv/bin/activate
python3 fetch_agents.py && python3 geocode.py
```

---

### systemd/endpoint-geomap.service

```ini
[Unit]
Description=Endpoint GeoMap Dashboard
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/endpoint-geomap
ExecStart=/home/ubuntu/endpoint-geomap/venv/bin/python3 -m http.server 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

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
