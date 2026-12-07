import os
from urllib.parse import urlparse

import requests

INPUT_FOLDER = "inputs"


def get_input(url):
    file_path = INPUT_FOLDER + "/" + urlparse(url).path.replace("/", "_")
    if not os.path.exists(file_path):
        session_cookie = os.getenv("SESSION_COOKIE")
        response = requests.get(url, headers={"Cookie": f"session={session_cookie}"})
        response.raise_for_status()

        with open(file_path, "wb") as f:
            f.write(response.content)

    with open(file_path, "r") as f:
        return [line.rstrip("\n") for line in f]
