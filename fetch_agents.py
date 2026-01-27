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
