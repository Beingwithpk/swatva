title: Detect Indian passport numbers
labels: good first issue,detector,help wanted

International student offices and placement cells often store passport numbers. Swatva should flag them.

## The format

One letter followed by seven digits, for example `K1234567` (made up).

## What to do

1. Add an `is_passport()` function.
2. This pattern is short and could match other codes, so use `needs_hint=True` with hints like `passport`, `પાસપોર્ટ`, `पासपोर्ट`.
3. Mask with `mask_keep_last4`.
4. Add tests that check a passport-looking value in a column called `roll_no` is **not** flagged.
5. Run `python scripts/sync_web.py` and `pytest`.

Use made-up numbers only.
