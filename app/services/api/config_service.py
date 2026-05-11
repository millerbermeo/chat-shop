import requests
import time

BASE_URL = "https://tu-api.com"

CACHE = {}
CACHE_TTL = 300

def fetch_endpoint(endpoint: str):
    url = f"{BASE_URL}/{endpoint}"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()


def get_cached_data(key: str, endpoint: str):
    now = time.time()

    # si no existe o expiró
    if key not in CACHE or (now - CACHE[key]["time"] > CACHE_TTL):
        try:
            data = fetch_endpoint(endpoint)
            CACHE[key] = {
                "data": data,
                "time": now
            }
        except Exception:
            # fallback si falla API
            return CACHE.get(key, {}).get("data", {})

    return CACHE[key]["data"]