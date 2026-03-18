# Rock Paper Scissors (Audited)

Audited and improved version of the original CLI game.

## Run

```bash
python3 rock_paper_scissors.py
```

## Test

```bash
pytest -q
```

## What was improved

- Added type hints and dataclass structure for readability/maintainability.
- Added graceful handling for `EOFError` and `KeyboardInterrupt`.
- Kept gameplay logic and user flow intact.
- Added automated pytest coverage for game logic and key edge cases.
