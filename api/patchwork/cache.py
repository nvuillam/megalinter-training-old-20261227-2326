"""Caches the reviewer suggestions of a repository for a few minutes."""

import hashlib
import time

import yaml

_CACHE: dict[str, tuple[float, list]] = {}


def cache_key(repo, author):
    """Return the cache key of a repository and a pull request author."""
    return hashlib.md5(f"{repo}:{author}".encode(), usedforsecurity=False).hexdigest()


def load_rules(path):
    """Read the scoring rules from a YAML file."""
    with open(path, encoding="utf-8") as rules:
        return yaml.safe_load(rules)


def remember(repo, author, suggestions):
    """Store the suggestions of a repository and author with the current time."""
    _CACHE[cache_key(repo, author)] = (time.time(), suggestions)
