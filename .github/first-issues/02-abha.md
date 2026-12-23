title: Detect ABHA health ID numbers
labels: good first issue,detector,help wanted

ABHA (Ayushman Bharat Health Account) numbers are 14-digit health IDs. College health centres and clinics are starting to record them. Recognising them is the first step towards Swatva working for clinics.

## The format

- **ABHA number:** 14 digits, often written in groups like `91-1234-5678-9012` or `91 1234 5678 9012` (made up)
- **ABHA address:** a username like `name@abdm`. This could be a second, separate detector.

## What to do

1. Add an `is_abha()` function that accepts 14 digits with optional spaces or hyphens.
2. 14 digits can collide with other long numbers, so use `needs_hint=True` with hints like `abha`, `health id`, `ayushman`, `આભા`, `आभा`.
3. Mark it `sensitive=True`, since it's health data.
4. Mask with `mask_keep_last4`.
5. Add tests, run `python scripts/sync_web.py` and `pytest`.

Use made-up numbers only.
