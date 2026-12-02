
#!/usr/bin/env python3
"""Retrieve home planets of all sentient species."""

import requests


def sentientPlanets():
    """Return a list of home planet names for sentient species."""

    url = "https://swapi-api.alx-tools.com/api/species/"
    planets = []

    while url:
        response = requests.get(url)
        data = response.json()

        for species in data["results"]:
            if species["designation"].lower() == "sentient":
                homeworld = species["homeworld"]

                if homeworld:
                    planet_response = requests.get(homeworld)
                    planet = planet_response.json()
                    planets.append(planet["name"])
                else:
                    planets.append("unknown")

        url = data["next"]

    return planets

