title: Add Marathi column-name hints
labels: good first issue,language,help wanted

Swatva reads column names in English, Gujarati and Hindi. Colleges in Maharashtra often use Marathi headers, and Swatva misses them.

## What to do

In `swatva/detectors.py`, add Marathi words to the `hint` patterns of the main detectors, for example:

- name: `नाव`
- father / mother: `वडील`, `आई`
- mobile: `भ्रमणध्वनी`
- address: `पत्ता`
- date of birth: `जन्मतारीख`
- caste: `जात`

Please check each word with a native speaker or a real Marathi form. These are starting suggestions.

Add a test in `tests/test_detectors.py` that `classify_column` recognises at least three Marathi headers, then run `python scripts/sync_web.py` and `pytest`.

Contributors for other languages (Tamil, Bengali, Telugu, Kannada and more) are very welcome too. Open a new issue for yours.
