import requests
import json

def sync_to_hubspot(data):
    data = json.loads(data)
    headers = {
        "Authorization": "Bearer pat-eu1-945520174-pdcnqzyuoin-durqzxphvkexde",
        "Content-Type": "application/json"
    }
    payload = {
        "properties": {
            "firstname": data.get("name", "Unknown"),
            "message": data.get("intent", ""),
            "budget": data.get("budget", ""),
            "urgency": data.get("urgency", "")
        }
    }
    url = "https://api.hubapi.com/crm/v3/objects/contacts"
    requests.post(url, headers=headers, json=payload)