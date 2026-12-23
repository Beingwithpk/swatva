# Contributing to Swatva

Thanks for helping. Swatva is built with the people who use it: college IT staff, students and developers. You don't need to be a privacy expert to contribute, and small changes are welcome.

## The one rule

**Never share real personal data.** Not in code, tests, issues, screenshots or pull requests. That includes real Aadhaar numbers, phone numbers, names or anything else that points to a real person, even if it's your own.

Use fake data instead. `scripts/make_sample_data.py` builds a whole fake college, and every value it makes is invented. If you need to show what a column looks like, type made-up values by hand.

## Ways to help

- **Tell us what Swatva missed or got wrong.** If it flagged a column that isn't personal data, or missed one that is, open a "Wrong or missed result" issue. Share the column name and a few made-up example values.
- **Share column names from your college's system.** Column names alone, like `stud_mob_no` or `વાલીનું નામ`, help Swatva recognise more real-world files. Never send the data in them.
- **Add a detector** for an Indian identifier Swatva doesn't know yet. See below.
- **Add a language.** Column-name hints for Marathi, Tamil, Bengali and other Indian languages are very welcome.
- **Improve the docs**, including translations of the quick start.

New here? Look for issues labelled [`good first issue`](https://github.com/nirmalpatel008/swatva/labels/good%20first%20issue).

## Set up

You need Python 3.10 or newer.

```
git clone https://github.com/nirmalpatel008/swatva.git
cd swatva
pip install -e ".[dev]"
pytest
```

All tests should pass before you change anything.

To try your change on the fake college:

```
python scripts/make_sample_data.py
swatva scan sample_data -o report
```

Then open `report/swatva-report.html`.

## How detection works

Everything lives in `swatva/detectors.py`. Each kind of personal data is one `Detector` in the `DETECTORS` list, with:

- `test`: a function that checks a single value, such as `is_pan`
- `hint`: a pattern for column names, including Gujarati and Hindi words
- `needs_hint`: `True` when the value test alone is too weak to trust, so the column name must agree
- `hint_only_ok`: `True` when the column name alone is enough, for free-form values like addresses
- `mask`: how values are hidden in reports
- `note`: one plain-English line of advice shown in the report
- `sensitive`: `True` for data that needs extra care, like caste, health or bank details

A column is reported when enough sampled values pass the test, or when the name matches and the rules above allow it.

## Adding a detector

1. Write a small `is_<thing>()` function next to the others. Keep it strict: a wrong flag wastes a college's time.
2. Add a `Detector(...)` entry to `DETECTORS`. Use `needs_hint=True` if the pattern could match ordinary numbers or codes.
3. Add tests in `tests/test_detectors.py`: values that should pass, values that should fail, and a `classify_column` check with a realistic column name.
4. If the identifier can appear inside notes or remarks, consider adding a pattern to `EMBEDDED`.
5. Run `python scripts/sync_web.py`. The browser version on swatva.org runs a copy of the same code, and a test fails if the copy is out of date.
6. Add a line to `CHANGELOG.md` under a new "Unreleased" heading.

## Pull requests

- Keep each pull request to one change.
- Explain what it does and how you tested it.
- Make sure `pytest` passes. GitHub runs the tests on Python 3.10, 3.12 and 3.14 for every pull request.
- Write in plain English, in code comments and in report text. Swatva's reports are read by college staff, not lawyers.

## Be kind

Treat everyone with respect. Many contributors are students or first-time open-source contributors. Questions are welcome, and there's no such thing as a silly one.

## Questions

Open an issue, or start a discussion on the pull request. If something in this guide is unclear, that's a bug in the guide, so tell us.
