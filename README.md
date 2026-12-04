# Warehouse Quality Release Gate

Validate a staging batch before atomically publishing it with SQLite transactions.

## Run and verify

Use Python 3.12+. Run `python demo.py` from this folder. The demo checks its results before printing them. Fixtures are synthetic and included in the script.

## Sample output

```text
Rejected duplicate B and negative C. Preserved prior snapshot and published corrected batch.
```
