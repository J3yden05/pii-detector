# PII Detector

A Python tool that searches text for phone numbers, emails, and SSNs, then redacts them.

## Examples

| Before | After |
|---|---|
| (704) 555-0123 | [PHONE] |
| ray@example.com | [EMAIL] |
| 000-12-3456 | [SSN] |

## Run the tests

```
python -m pip install pytest
python -m pytest
```

## Limitations

It does not catch names or SSNs without dashes yet.