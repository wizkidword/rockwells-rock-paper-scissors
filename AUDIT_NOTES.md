# Audit Notes - rock_paper_scissors.py

## Findings

1. **No graceful handling for interrupted input**
   - Original script could crash with `EOFError`/`KeyboardInterrupt` during `input()` calls.
2. **Maintainability opportunities**
   - No type hints.
   - Class setup could be cleaner and easier to test.
3. **Testability gap**
   - No automated tests existed.

## Fixes Applied

- Added `_read_input()` wrapper to safely handle `EOFError` and `KeyboardInterrupt`.
- Refactored class to a `@dataclass` with explicit field types.
- Kept winner logic behavior unchanged while making method signatures explicit.
- Added pytest suite covering:
  - all winner outcomes,
  - invalid input behavior,
  - score updates,
  - EOF handling.

## Compatibility / Behavior Preservation

- Preserved original choices: `rock`, `paper`, `scissors`.
- Preserved round flow and scoreboard output style.
- Preserved return contract of `play_round()` (`None` on invalid input).
