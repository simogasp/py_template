# py-template

[![CI](https://github.com/simogasp/py_template/actions/workflows/ci.yml/badge.svg)](https://github.com/simogasp/py_template/actions/workflows/ci.yml)
[![Codacy Badge](https://app.codacy.com/project/badge/Grade/c2bceea17b14459f865c52c34a50af94)](https://app.codacy.com/gh/simogasp/py_template/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)
[![codecov](https://codecov.io/gh/simogasp/py_template/graph/badge.svg?token=rjPCAMw2ub)](https://codecov.io/gh/simogasp/py_template)

A template for Python projects, using:

- [uv](https://docs.astral.sh/uv/) for environments, dependencies and packaging
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting
- [ty](https://docs.astral.sh/ty/) for type checking
- [pytest](https://docs.pytest.org/) for testing, with coverage through `pytest-cov`
- [Codecov](https://about.codecov.io/) and [Codacy](https://www.codacy.com/) for
  coverage reports
- GitHub Actions for CI, and Dependabot for dependency updates

## Getting started

[Install uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```bash
uv sync                               # create .venv and install everything
uv run py-template Ada                # run the example command
uv run python -m py_template Ada      # same, as a module
```

For building, testing, linting and coverage setup, see [BUILD.md](BUILD.md).

## License

Distributed under the [MIT license](LICENSE).

## Using this template

Create your repository with **Use this template** on GitHub, or with:

```bash
gh repo create my-project --template <owner>/<template-repo> --private --clone
```

Either way, the template repository must have
*Settings → General → Template repository* enabled.

The steps below rename the project to `my-project`, imported as `my_project`.
The distribution and command names use hyphens; the Python package uses
underscores.

### 1. Rename the package

```bash
git mv src/py_template src/my_project
```

Then replace the old names:

| File                 | What to change                                             |
| -------------------- | ---------------------------------------------------------- |
| `pyproject.toml`     | `[project] name` → `my-project`                            |
| `pyproject.toml`     | `[project.scripts]` → `my-project = "my_project.cli:main"` |
| `pyproject.toml`     | `[tool.coverage.run] source` → `["my_project"]`            |
| `tests/test_core.py` | `from py_template ...` → `from my_project ...`             |
| `tests/test_cli.py`  | `from py_template.cli ...` → `from my_project.cli ...`     |
| `README.md`          | title, description and commands                            |
| `BUILD.md`           | package name in the project layout                         |

To find any occurrence you missed (these instructions will match too):

```bash
git grep -nE "py[-_]template"
```

### 2. Update the metadata

In `pyproject.toml`, set `description`, `authors` and `version`.

The template is under the MIT license. In [LICENSE.md](LICENSE.md), update the year and
the copyright holder. To use another license, replace that file and change
`license` in `pyproject.toml`; for a private project, you can delete the file
along with `license` and `license-files`.

### 3. Choose the Python versions

The template supports Python 3.12 and newer, and tests 3.12 to 3.15. To change
this, keep these consistent:

- `requires-python` in `pyproject.toml`
- `.python-version`, used for local development and the CI lint job
  (`uv python pin 3.13` updates it)
- `matrix.python-version` in `.github/workflows/ci.yml`

### 4. Regenerate the lock file and verify

The lock file contains the project name, so it must be updated after renaming.

```bash
uv lock
uv sync
uv run ruff check --fix   # the new name may change the import order
uv run ruff format
uv run ty check
uv run pytest
```

### 5. Replace the example code

Replace `core.py`, `cli.py`, the exports in `__init__.py` and the tests with your
own. If you do not need a command line tool, delete `cli.py`, `__main__.py`,
`tests/test_cli.py` and the `[project.scripts]` section.

Adapt [AGENTS.md](AGENTS.md) to your project's development guidelines and tools.

Replace this template project's changelog with a fresh copy of the
[changelog template](changelog_template.md), then replace its placeholder
entries with your project's changes:

```bash
cp changelog_template.md CHANGE.md
```

### 6. Check the GitHub settings

- CI runs on pull requests and on pushes to `main` or `master`.
- Secrets are not copied from the template: set up
  [coverage reports](BUILD.md#coverage-reports) for each new repository.
- Consider protecting the default branch and requiring the CI jobs to pass.
- Actions are pinned to commit SHAs; Dependabot proposes their updates.

Once done, delete this **Using this template** section.

### 7. Update the license

If you are using the MIT license, update the year and the copyright holder in
[LICENSE.md](LICENSE.md). If you choose another license, replace the file accordingly
and update `license` and `license-files` in `pyproject.toml`.
