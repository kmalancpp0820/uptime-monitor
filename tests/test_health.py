import os
import requests

BASE_URL = os.getenv("APP_URL", "http://localhost:5001")
TIMEOUT = 5


def test_root_returns_200():
    r = requests.get(f"{BASE_URL}/", timeout=TIMEOUT)
    assert r.status_code == 200


def test_health_endpoint_reports_ok():
    r = requests.get(f"{BASE_URL}/health", timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_items_endpoint_returns_list():
    r = requests.get(f"{BASE_URL}/api/items", timeout=TIMEOUT)
    assert r.status_code == 200
    assert isinstance(r.json()["items"], list)
