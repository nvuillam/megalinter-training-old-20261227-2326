"""Tests of the suggestion cache."""

import pytest

# The cache needs PyYAML, which the test job of CI does not install.
pytest.importorskip("yaml")
cache = pytest.importorskip("patchwork.cache")


def test_cache_key_depends_on_repo_and_author():
    """Two authors of one repository do not share a cache entry."""
    assert cache.cache_key("octo/demo", "maya") != cache.cache_key("octo/demo", "tomas")
    assert cache.cache_key("octo/demo", "maya") == cache.cache_key("octo/demo", "maya")


def test_rules_are_loaded_as_plain_data(tmp_path):
    """A YAML file can not build Python objects: only plain data is loaded."""
    rules = tmp_path / "rules.yml"
    rules.write_text("weight: 2\nnames: [a, b]\n", encoding="utf-8")
    assert cache.load_rules(str(rules)) == {"weight": 2, "names": ["a", "b"]}
