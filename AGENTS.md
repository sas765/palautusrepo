# Repository guide

- This repository contains independent weekly exercises, not a shared Python workspace. Run `uv` commands from the exercise directory containing the relevant `pyproject.toml`; there is no root-level test or lint command.
- Projects require Python `>=3.14`; use Python 3.14 (`.python-version` where present).

## Projects and checks

- `viikko1/nhl-statistics` and `viikko1/riippuvuuksien-injektointi`: `uv run pytest`; focused tests: `uv run pytest src/tests/player_test.py` and `uv run pytest src/tests/laskin_test.py`, respectively.
- `viikko2/nhl-reader`: CLI is `src/index.py` (`uv run python src/index.py`); tests: `uv run pytest`; lint: `uv run pylint src`. `.pylintrc` excludes tests and sets strict limits (`max-statements=10`, `max-args=4`, `max-nested-blocks=2`).
- `viikko2/uv-web`: `uv run uv-web` runs `main` in `src/uv_web/__init__.py`.
- `viikko3/hello-robot`: `uv run robot src/tests`; focused suite: `uv run robot src/tests/increase_counter.robot`.
- `viikko4/maksukortti-mock` and `viikko4/verkkokauppa`: `uv run pytest`; focused tests: `uv run pytest src/tests/kassapaate_test.py` and `uv run pytest src/tests/kauppa_test.py`, respectively.
- `viikko4/mock-demo`: `uv run pytest`; modules and `index.py` are at project root, and tests are in `tests/` (e.g. `uv run pytest tests/kauppa_test.py`).
- `viikko4/tdd-ostoskori`: `uv run pytest`; focused test: `uv run pytest`. Code of `ostos.py` and `tuote.py` should not be changed. Tests should not be edited unless explicitly asked. Always implement absolutely minimal code that makes the tests pass.
- `viikko7/kivi-paperi-sakset`: run the CLI with `uv run python src/index.py` from that exercise directory. The exercise has no tracked tests or test/lint configuration; Python 3.14 is selected by `.python-version`. Existing code must be utilized as much as possible, and game logic is not to be implemented.

## Login browser tests (`viikko3/login`)

- Start Flask separately with `uv run flask --app src/app run --host 127.0.0.1 --port 5000`, then run `uv run robot --variable HEADLESS:true src/tests` (or a suite such as `src/tests/register.robot`). Browser tests default to visible Chromium.
- The Robot resource and `src/AppLibrary.py` both hard-code port 5000; `src/index.py` uses 5001, and overriding Robot's `SERVER` does not change the helper's URL.
- App/routes are in `src/app.py`; credential validation is in `src/services/user_service.py`. Robot setup resets state through `POST /tests/reset` and creates users over HTTP via `AppLibrary.py`.
