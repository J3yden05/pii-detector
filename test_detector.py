from detector import redact 

def test_phone_with_dashes():
    assert redact("704-555-0123") == "[PHONE]"

def test_phone_with_dots():
    assert redact("704.555.0123") == "[PHONE]"

def test_phone_with_parentheses():
    assert redact("(704) 555-0123") == "[PHONE]"

def test_phone_with_nothing():
    assert redact("7045550123") == "[PHONE]"

def test_email():
    assert redact("sam@test.com") == "[EMAIL]"

def test_ssn_with_dashes():
    assert redact("000-12-3456") == "[SSN]"

def test_name_and_phone():
    assert redact("Maria Lopez called 704-555-0123") == "[NAME] called [PHONE]"