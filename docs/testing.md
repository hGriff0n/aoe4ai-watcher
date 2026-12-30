
## Code Tests

### Writing Tests

Tests for the `aoe4ai` package are written in `tests/`.

#### SCAR files

Mod SCAR is tested with the Mod test runner (next section). Keep `*.scar` files short and simple to enable easy readability. DO NOT write tests to validate the specific sequence of characters in these files.

### Writing gamemod tests

Read [writing_tests.md](codemap/modtest-framework/writing_tests.md) if you need to write tests for a mod's SCAR.

### Running Tests

#### Package tests

`uv run pytest` at the repo root runs the `aoe4ai` tests (`tests/`); `uv run` syncs the environment first. They need no game: they feed `Session` sample log and `DataCRCNNN.txt` text, and write recorder files into `tmp_path` through `tests/recorder.py`, whose `write()` fails a test when the file breaks `schemas/tick.schema.json`.

`tests/test_component_versions.py` fails when a library `Component`'s code doesn't match its version lock entry; its message gives the commands that fix it ([component-versions.md](component-versions.md#bump-a-component)).

#### Mod tests

Run tests for an individual gamemod with `cd gamemod/<mod> && uv run pytest`.

`aoe4ai2`'s tests install the `aoe4ai` package from this checkout (editable) and run the command scripts the library writes, so a change to `src/aoe4ai/gameshim/command_scripts.py` can break them: run them for it too.

#### Mod Framework tests

Run tests for the aoe4 mod framework with `cd modtest-framework && uv run pytest`. This only validates the fake and the framework itself, it does not validate or test specific mods.

#### Research tests

`uv run pytest docs/research/command-probe/code` at the repo root tests the live-session tool ([command-probe](research/command-probe/readme.md#live-session)) against a fake mod. The root `uv run pytest` leaves it out. It imports the package tests' `tests/recorder.py` and `tests/test_session.py`, so a change there can break it.

`test_scripts.py` there runs the scripts of `commands.py` in the Mod test runner, and is skipped unless `modtest` is installed: `uv run --with-editable ./modtest-framework pytest docs/research/command-probe/code`.

#### Human Playtesting

Mod tests cover the mod's own logic against the fakes. Engine behavior (what a command does, event payloads, the behaviors in the assumed-behaviors table) can only be verified by asking the human to launch the game and then looking at the post-match logs.
