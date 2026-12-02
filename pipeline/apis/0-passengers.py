
#!/usr/bin/env python3
"""Find starships based on their passenger capacity."""

import requests


def availableShips(passengerCount):
    """Return ships that can carry at least passengerCount passengers."""

    url = "https://swapi-api.alx-tools.com/api/starships/"
    ships = []

    while url:
        response = requests.get(url)
        data = response.json()

        for ship in data["results"]:
            passengers = ship["passengers"]

            # Remove commas from large passenger numbers.
            passengers = passengers.replace(",", "")

            # Ignore unknown or non-numeric passenger capacities.
            if passengers.isdigit():
                if int(passengers) >= passengerCount:
                    ships.append(ship["name"])

        # Move to the next page.
        url = data["next"]

    return ships

