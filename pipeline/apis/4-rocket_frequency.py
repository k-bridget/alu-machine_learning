
#!/usr/bin/env python3
"""Display the number of launches per rocket."""

import requests


if __name__ == "__main__":
    launches_url = "https://api.spacexdata.com/v4/launches"
    rockets_url = "https://api.spacexdata.com/v4/rockets"

    # Retrieve all launches and rockets.
    launches_response = requests.get(launches_url)
    rockets_response = requests.get(rockets_url)

    launches = launches_response.json()
    rockets = rockets_response.json()

    # Create a dictionary mapping rocket IDs to names.
    rocket_names = {}

    for rocket in rockets:
        rocket_names[rocket["id"]] = rocket["name"]

    # Count launches for each rocket.
    rocket_counts = {}

    for launch in launches:
        rocket_id = launch["rocket"]

        if rocket_id in rocket_counts:
            rocket_counts[rocket_id] += 1
        else:
            rocket_counts[rocket_id] = 1

    # Convert rocket IDs into names and sort the results.
    results = []

    for rocket_id, count in rocket_counts.items():
        rocket_name = rocket_names[rocket_id]
        results.append((rocket_name, count))

    results.sort(key=lambda item: (-item[1], item[0]))

    # Display the results.
    for name, count in results:
        print("{}: {}".format(name, count))

