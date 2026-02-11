import requests
import time

def wait_for_api():
    for _ in range(10):
        try:
            r = requests.get("http://api:5000/health")
            if r.status_code == 200:
                return
        except:
            pass
        time.sleep(2)
    raise Exception("API not ready")

def test_integration():
    wait_for_api()

    r = requests.get("http://api:5000/write")
    assert r.status_code == 200
