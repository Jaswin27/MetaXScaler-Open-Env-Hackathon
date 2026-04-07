import requests
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")

def run():
    print("[START]")

    # RESET
    res = requests.post(f"{API_BASE_URL}/reset")
    state = res.json()

    print("[STEP] reset:", state)

    done = False
    step_count = 0

    while not done and step_count < 10:
        action = {"type": "work"}

        res = requests.post(f"{API_BASE_URL}/step", json=action)
        result = res.json()

        print("[STEP]", result)

        done = result["done"]
        step_count += 1

    print("[END]")


if __name__ == "__main__":
    run()