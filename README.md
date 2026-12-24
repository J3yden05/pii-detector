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
python -m spacy download en_core_web_sm
python -m pytest
```

## Limitations

- It can miss lowercase names, and first names that are also places such as Charlotte or Jordan.
- It does not catch SSNs without dashes yet.