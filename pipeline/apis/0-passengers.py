
#!/usr/bin/env python3
"""Find starships that can carry a given number of passengers."""

import requests


def availableShips(passengerCount):
    """Return a list of ships that can carry passengerCount passengers."""

    url = "https://swapi-api.alx-tools.com/api/starships/"
    ships = []

    while url:
        response = requests.get(url)
        data = response.json()

        for ship in data["results"]:
            passengers = ship["passengers"].replace(",", "")

            if passengers.isdigit():
                if int(passengers) >= passengerCount:
                    ships.append(ship["name"])

        url = data["next"]

    return ships

