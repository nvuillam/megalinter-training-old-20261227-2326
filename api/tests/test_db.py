"""Tests of the database access."""

import sqlite3

from patchwork import db


def test_repo_name_is_not_interpreted_as_sql(tmp_path, monkeypatch):
    """A repository name with SQL in it matches nothing."""
    database = str(tmp_path / "test.db")
    monkeypatch.setattr(db, "DATABASE", database)
    connection = sqlite3.connect(database)
    connection.execute(
        "create table pull_requests "
        "(id integer, repo text, title text, author text, state text)"
    )
    connection.execute(
        "insert into pull_requests values (1, 'octo/demo', 't', 'a', 'open')"
    )
    connection.commit()
    assert len(db.find_pull_requests("octo/demo")) == 1
    assert db.find_pull_requests("x' OR '1'='1") == []
