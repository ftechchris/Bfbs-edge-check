import json
import time
from pathlib import Path

import requests


CONFIG = Path(__file__).resolve().parent.parent / "config" / "streams.json"


def check_stream(name, url):
    start = time.monotonic()

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "broadcast-edge-check/1.0"},
        )

        elapsed = (time.monotonic() - start) * 1000

        print(
            f"{name}: "
            f"HTTP {response.status_code} "
            f"({elapsed:.0f} ms)"
        )

    except requests.RequestException as exc:
        print(f"{name}: FAILED: {exc}")


def main():
    with CONFIG.open() as handle:
        config = json.load(handle)

    for stream in config["streams"]:
        check_stream(stream["name"], stream["url"])


if __name__ == "__main__":
    main()
