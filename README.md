# PII Detector

A Python tool that finds and redacts names, phone numbers, emails, and SSNs in text. It uses a pretrained spaCy model for names and regex for everything else.

## Examples

| Before | After |
|---|---|
| Maria Lopez called | [NAME] called |
| (704) 555-0123 | [PHONE] |
| ray@example.com | [EMAIL] |
| 000-12-3456 | [SSN] |

## Run the tests

```
python -m pip install pytest spacy
python -m spacy download en_core_web_lg
python -m pytest
```

## Results

Tested on 20 sentences I wrote, containing 18 names. A match only counts if it is exact.

| Model | Recall | Precision |
|---|---|---|
| en_core_web_sm | 0.67 | 0.92 |
| en_core_web_lg | 0.89 | 0.94 |

Run it with `python evaluate.py`.

## Limitations

- It can miss first names that are also places, such as Charlotte or Jordan.
- It sometimes hides extra words next to a name.
- The test set is small, with only 18 names.
- It does not catch SSNs without dashes yet.