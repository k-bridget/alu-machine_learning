
#!/usr/bin/env python3
"""Display information about the next SpaceX launch."""

import requests


if __name__ == "__main__":
    url = "https://api.spacexdata.com/v4/launches/upcoming"

    response = requests.get(url)
    launches = response.json()

    # Find the launch with the earliest date_unix.
    upcoming = min(launches, key=lambda launch: launch["date_unix"])

    # Get the launch name and local date.
    launch_name = upcoming["name"]
    launch_date = upcoming["date_local"]

    # Retrieve rocket information.
    rocket_id = upcoming["rocket"]
    rocket_url = "https://api.spacexdata.com/v4/rockets/{}".format(
        rocket_id
    )
    rocket_response = requests.get(rocket_url)
    rocket = rocket_response.json()
    rocket_name = rocket["name"]

    # Retrieve launchpad information.
    launchpad_id = upcoming["launchpad"]
    launchpad_url = "https://api.spacexdata.com/v4/launchpads/{}".format(
        launchpad_id
    )
    launchpad_response = requests.get(launchpad_url)
    launchpad = launchpad_response.json()

    launchpad_name = launchpad["name"]
    launchpad_locality = launchpad["locality"]

    # Display the result.
    print("{} ({}) {} - {} ({})".format(
        launch_name,
        launch_date,
        rocket_name,
        launchpad_name,
        launchpad_locality
    ))

