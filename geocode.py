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
