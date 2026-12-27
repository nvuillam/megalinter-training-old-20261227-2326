"""Tests of the formatting helpers."""

import json

from patchwork.format import format_reviewers, format_suggestions


def test_reviewers_are_joined_without_empty_names():
    """Empty and blank names are skipped."""
    assert format_reviewers(["maya", " ", "tomas", ""]) == "maya, tomas"


def test_separator_is_configurable():
    """The caller chooses the separator."""
    assert format_reviewers(["maya", "tomas"], separator=" / ") == "maya / tomas"


def test_suggestions_are_returned_as_json():
    """The repository and its reviewers come back as JSON."""
    body = json.loads(format_suggestions("octo/demo", ["maya"]))
    assert body == {"repo": "octo/demo", "suggestions": ["maya"]}
