# Building and development

See the [README](README.md#getting-started) for installation and running the
example. Development requires [uv](https://docs.astral.sh/uv/).

## Development

| Task                   | Command                      |
| ---------------------- | ---------------------------- |
| Install dependencies   | `uv sync`                    |
| Run tests              | `uv run pytest`              |
| Run tests and coverage | `uv run pytest --cov`        |
| Lint                   | `uv run ruff check`          |
| Lint and auto-fix      | `uv run ruff check --fix`    |
| Check formatting       | `uv run ruff format --check` |
| Format                 | `uv run ruff format`         |
| Type check             | `uv run ty check`            |
| Build distributions    | `uv build`                   |

Add dependencies with `uv add <package>`, or `uv add --dev <package>` for
development tools. Commit the updated `uv.lock`: CI runs `uv sync --locked` and
fails if it is out of date.

## Docstrings

Ruff requires docstrings on all public modules, classes and functions, tests
included, following the
[Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings).
`Returns:`, `Yields:` and `Raises:` sections are required where they apply, and
an `Args:` section, if present, must describe every argument. Ruff cannot require
the `Args:` section itself, so check that in review.

```python
def greet(name: str) -> str:
    """Return a greeting for `name`.

    Args:
        name: Who to greet.

    Returns:
        The greeting message.

    Raises:
        ValueError: If `name` is blank.
    """
```

The section checks (`DOC` rules) are Ruff preview rules, so review them when
upgrading Ruff. See [AGENTS.md](AGENTS.md) for development guidelines.

## Coverage reports

CI uploads `coverage.xml` to Codecov and Codacy from the first test job. Codacy
is skipped for SHA-256 Git repositories; Codecov is unaffected. Uploads are
skipped until their tokens exist, except that Codecov is tried without a token
for pull requests from forks:

1. Add the repository on [Codecov](https://app.codecov.io/) and copy its upload
   token.
2. Add the repository on [Codacy](https://app.codacy.com/) and copy its project
   API token, from the coverage settings.
3. Store them as repository secrets (*Settings → Secrets and variables →
   Actions*), or with:

   ```bash
   gh secret set CODECOV_TOKEN
   gh secret set CODACY_PROJECT_TOKEN
   ```

Pull requests from forks and from Dependabot cannot read these secrets. Codacy is
skipped for them; Codecov is tried without a token for forks only.

The Codacy action is pinned, but it downloads the latest reporter script each
time it runs.

## Project layout

```text
.
├── .github/
│   ├── workflows/ci.yml   # lint, type check and test
│   └── dependabot.yml     # monthly dependency updates
├── src/py_template/
│   ├── __init__.py        # public API
│   ├── __main__.py        # `python -m py_template`
│   ├── cli.py             # command line entry point
│   ├── core.py            # example logic
│   └── py.typed           # marks the package as typed
├── tests/
├── .python-version        # Python used for local development
├── AGENTS.md              # development guidelines for coding agents
├── BUILD.md               # build and development instructions
├── LICENSE                # MIT license
├── pyproject.toml         # metadata and tool configuration
└── uv.lock                # locked dependencies
```
