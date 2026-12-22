# Basic Helpers

## Project overview

This is a reusable Python library used by the OSM Routing project
and other related Python projects.

## Python environment

- Python 3.14
- Source code is located in src/basic_helpers/
- Tests are located in tests/
- Package configuration is in pyproject.toml

## Setup

Install the package and development dependencies:

    python -m pip install -e ".[dev,typecheck]"

## Validation

Before submitting changes, run:

    ruff check .
    ruff format --check .
    mypy src/
    pytest -m "not integration and not localdata"

## Coding conventions

- Use type annotations for public functions.
- Prefer the Python standard library where appropriate.
- Use NumPy for numerical operations.
- Keep public APIs backwards compatible.
- Do not introduce unnecessary dependencies.
- Use UTF-8 for text files.
- Prefer deterministic behaviour.
- Avoid relying on unordered set iteration.
- Use pathlib for filesystem operations.

## Testing

- Add or update tests for changed behaviour.
- Unit tests must not require internet access.
- Unit tests must not depend on external datasets.
- Use pytest fixtures and temporary directories.
- Mark tests requiring external data as integration or localdata.

## Restrictions

- Do not modify unrelated modules.
- Do not perform broad refactoring unless requested.
- Do not commit generated files.
- Do not change public APIs without explaining the impact.