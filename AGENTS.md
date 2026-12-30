## Development guidelines

* Write clear and modular code that can be tested.
* Small, Readable Functions: Prefer concise, single-responsibility functions (aiming for ~30–40 lines as a soft guideline unless a cohesive mathematical routine is clearer intact) with descriptive names so the logic reads clearly.
* Document the code and each function clearly using docstrings following google style. Write the documentation as if the reader would be able to write a unit test for the function based solely on the documentation. Document the valid input types and value ranges for each argument, the return value for empty and boundary inputs, and each exception raised along with the condition that triggers it.
* Always use type hints for function arguments and return types. Use `Final` for constants.
* Write unit tests for all functions and modules, ensuring that all edge cases are covered. The tests are in the `tests` directory and use the `pytest` framework.
* Use PEP 8 conventions.
* The project uses `uv` for dependency management and task automation, `ruff` for linting (`uv run ruff check`), and `ty` for type checking (`uv run ty check`).
