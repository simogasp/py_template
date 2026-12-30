"""Tests for the core logic."""

import pytest

from py_template import greet


@pytest.mark.parametrize("name", ["Ada", "  Ada  "])
def test_greet(name: str) -> None:
    """The name is greeted without surrounding whitespace."""
    assert greet(name) == "Hello, Ada!"


@pytest.mark.parametrize("name", ["", "   "])
def test_greet_rejects_empty_name(name: str) -> None:
    """A blank name is an error."""
    with pytest.raises(ValueError, match="must not be empty"):
        greet(name)
