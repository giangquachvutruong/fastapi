import os
import requests

try:
    KEYCLOAK_BASE = os.getenv("KEYCLOAK_BASE", "http://127.0.0.1:8080")
    REALM = os.getenv("KEYCLOAK_REALM", "master")  # default realm; replace with your realm name
    CLIENT_ID = os.getenv("KEYCLOAK_CLIENT_ID", "admin-cli")
    USERNAME = os.getenv("KEYCLOAK_USERNAME", "admin")
    PASSWORD = os.getenv("KEYCLOAK_PASSWORD", "admin")

    token_url = f"{KEYCLOAK_BASE}/realms/{REALM}/protocol/openid-connect/token"

    data = {
        "grant_type": "password",   # for quick testing; not ideal for production
        "client_id": CLIENT_ID,
        "username": USERNAME,
        "password": PASSWORD,
    }

    r = requests.post(token_url, data=data, timeout=15)
    r.raise_for_status()
    token = r.json()["access_token"]
    print("ACCESS TOKEN:", token)
except requests.exceptions.RequestException as e:
    print("Error obtaining access token:", e)
except Exception as r:
    print("Unexpected response structure:", r)