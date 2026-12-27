"""Formatting helpers for the reviewer suggestions."""

import json
from typing import Iterable


def format_reviewers(reviewers: Iterable[str], separator=", ") -> str:
    """Join the reviewers in one line, skipping the empty names."""
    names = [name.strip() for name in reviewers if name.strip()]
    return separator.join(names)


def format_suggestions(repo: str, reviewers: Iterable[str]) -> str:
    """Return the suggestions of a repository as a JSON string."""
    return json.dumps({"repo": repo, "suggestions": list(reviewers)})
