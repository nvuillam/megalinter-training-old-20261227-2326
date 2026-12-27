# Patchwork

Instructions for the coding agents working in this repository.

## Project

- `api/`: the Python service. Its tests are in `api/tests/`
- `web/`: the TypeScript page
- `scripts/`, `db/` and `config/`: deployment, database schema and settings

## How to work

- Work on a branch and open a pull request to `main`. Never push to `main`
- Add or update a test with each change of the API
- Run the tests before you open a pull request. From the `api` folder:
  `uv run --no-project --with pytest python -m pytest`
- Check your work with MegaLinter on this machine before saying it is done. From the repository
  root: `npx mega-linter-runner@beta --native`
- Never disable a rule, a linter or a check, and never add an inline suppression or a threshold,
  without asking the user first
- Give the pull request a title that says what changes for the user
