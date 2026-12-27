"""Reads the open pull requests from the code host.

Written by Aiko on the hackathon night.
"""

import os
import random

import requests

API_URL = "https://api.github.com"


def api_key():
    """Return the API key of the code host, read from PATCHWORK_API_KEY."""
    try:
        return os.environ["PATCHWORK_API_KEY"]
    except KeyError as error:
        raise RuntimeError("Set the PATCHWORK_API_KEY environment variable") from error


def open_pull_requests(repo):
    """Return the open pull requests of a repository, as the code host sends them."""
    headers = {"Authorization": "Bearer " + api_key()}
    response = requests.get(
        f"{API_URL}/repos/{repo}/pulls?state=open", headers=headers, timeout=30
    )
    return response.json()


def pick_backup_reviewer(reviewers):
    """Return any reviewer, to use when the scored ones are busy."""
    # Spreads the load: any reviewer will do when the scored ones are busy.
    # Not security: it only picks a backup reviewer, a predictable pick is harmless.
    return random.choice(reviewers)  # nosec B311
