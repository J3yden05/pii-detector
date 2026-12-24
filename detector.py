import re
import spacy

nlp = spacy.load("en_core_web_lg")

EMAIL = r"[\w.+-]+@[\w-]+\.[\w.-]*\w"
PHONE = r"\(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}"
SSN = r"\d{3}-\d{2}-\d{4}"

def find_emails(text):
    return re.findall(EMAIL, text)

def find_phones(text):
    return re.findall(PHONE, text)

def find_ssns(text):
    return re.findall(SSN, text)

def find_names(text):
    names = []
    for ent in nlp(text).ents:
        if ent.label_ == "PERSON":
            names.append(ent.text)
    return names

def redact(text):
    text = re.sub(EMAIL, "[EMAIL]", text)
    text = re.sub(PHONE, "[PHONE]", text)
    text = re.sub(SSN, "[SSN]", text)
    for name in find_names(text):
        text = text.replace(name, "[NAME]")
    return text



