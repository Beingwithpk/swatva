title: Detect voter ID (EPIC) numbers
labels: good first issue,detector,help wanted

Colleges often keep voter ID numbers for student elections, NSS and hostel forms. Swatva doesn't recognise them yet.

## The format

A voter ID (EPIC) number is usually three letters followed by seven digits, for example `ABC1234567` (made up).

## What to do

1. Add an `is_epic()` function in `swatva/detectors.py`: three uppercase letters, then seven digits, ignoring spaces.
2. Add a `Detector` entry. Because the pattern is fairly specific, `needs_hint=False` may be fine, but check it doesn't match student IDs in `sample_data`.
3. Column-name hint ideas: `voter`, `epic`, `election card`, `મતદાર`, `मतदाता`.
4. Mask with `mask_keep_last4`.
5. Add tests in `tests/test_detectors.py`, then run `python scripts/sync_web.py` and `pytest`.

See [CONTRIBUTING.md](https://github.com/nirmalpatel008/swatva/blob/main/CONTRIBUTING.md#adding-a-detector) for the steps. Use made-up numbers only.
