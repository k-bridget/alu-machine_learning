
#!/usr/bin/env python3
"""Retrieve a GitHub user's location."""

import sys
import requests
import time
import math


if __name__ == "__main__":
    url = sys.argv[1]

    response = requests.get(url)

    if response.status_code == 200:
        user = response.json()
        print(user.get("location"))

    elif response.status_code == 404:
        print("Not found")

    elif response.status_code == 403:
        reset_time = int(response.headers["X-RateLimit-Reset"])
        current_time = time.time()

        minutes = math.ceil((reset_time - current_time) / 60)
        print("Reset in {} min".format(max(0, minutes)))

