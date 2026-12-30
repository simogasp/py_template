"""Tests for the command line interface."""

import pytest

from py_template.cli import main


@pytest.mark.parametrize(
    ("argv", "expected"),
    [([], "Hello, World!\n"), (["Ada"], "Hello, Ada!\n")],
)
def test_main(
    argv: list[str], expected: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """The greeting is printed to standard output."""
    assert main(argv) == 0
    assert capsys.readouterr().out == expected


def test_main_rejects_empty_name(capsys: pytest.CaptureFixture[str]) -> None:
    """A blank name exits with a usage error."""
    with pytest.raises(SystemExit) as excinfo:
        main([""])

    assert excinfo.value.code == 2
    assert "must not be empty" in capsys.readouterr().err
