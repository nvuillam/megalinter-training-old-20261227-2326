"""Reads the open pull requests from the code host.

Written by Aiko on the hackathon night.
"""

import random

import requests

# HACKATHON-TODO: read the key from the environment before the demo
PATCHWORK_API_KEY = "pwk_Q7m2Xr9LtB4vN8cK1sD6hJ3fW0yZ5pAe"
API_URL = "https://api.github.com"


def open_pull_requests(repo):
    """Return the open pull requests of a repository, as the code host sends them."""
    headers = {"Authorization": "Bearer " + PATCHWORK_API_KEY}
    response = requests.get(
        f"{API_URL}/repos/{repo}/pulls?state=open", headers=headers, timeout=30
    )
    return response.json()


def pick_backup_reviewer(reviewers):
    """Return any reviewer, to use when the scored ones are busy."""
    # Spreads the load: any reviewer will do when the scored ones are busy.
    # Not security: it only picks a backup reviewer, a predictable pick is harmless.
    return random.choice(reviewers)  # nosec B311
