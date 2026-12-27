"""Tests of the reviewer scoring."""

from patchwork.scoring import review_label, suggest_reviewers


def test_author_is_never_suggested():
    """The author of a pull request does not review it."""
    pulls = [(1, "Fix login", "maya"), (2, "Add page", "tomas")]
    assert "maya" not in suggest_reviewers(pulls, "maya")


def test_at_most_three_reviewers():
    """Three reviewers are suggested at most by default."""
    pulls = [(n, "Change", name) for n, name in enumerate(["a", "b", "c", "d", "e"])]
    assert len(suggest_reviewers(pulls, "z")) <= 3


def test_reviewer_count_is_configurable():
    """The caller chooses how many reviewers are suggested."""
    pulls = [(n, "Change", name) for n, name in enumerate(["a", "b", "c", "d", "e"])]
    assert len(suggest_reviewers(pulls, "z", 2)) == 2
    assert len(suggest_reviewers(pulls, "z", 5)) == 5


def test_review_label_formats_the_count():
    """The label shows the number of reviews."""
    assert review_label(3) == "Reviews: 3"
