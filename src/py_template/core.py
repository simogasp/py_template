"""Core logic. Replace this stub with your own code."""


def greet(name: str) -> str:
    """Return a greeting for `name`.

    Args:
        name: Who to greet. Surrounding whitespace is ignored.

    Returns:
        The greeting message.

    Raises:
        ValueError: If `name` is empty or contains only whitespace.
    """
    stripped = name.strip()
    if not stripped:
        msg = "name must not be empty"
        raise ValueError(msg)
    return f"Hello, {stripped}!"
