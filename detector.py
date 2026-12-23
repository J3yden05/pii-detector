import re

EMAIL = r"[\w.+-]+@[\w-]+\.[\w.-]*\w"
PHONE = r"\(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}"
SSN = r"\d{3}-\d{2}-\d{4}"

def find_emails(text):
    return re.findall(EMAIL, text)

def find_phones(text):
    return re.findall(PHONE, text)

def find_ssns(text):
    return re.findall(SSN, text)

def redact(text):
    text = re.sub(EMAIL, "[EMAIL]", text)
    text = re.sub(PHONE, "[PHONE]", text)
    text = re.sub(SSN, "[SSN]", text)
    return text



