from analyzer import rate

def test_common_password_is_weak():
    label, _, _ = rate("password")
    assert label == "Weak"

def test_long_mixed_password_is_strong():
    label, _, _ = rate("Tr0ub4dor&3-Zebra-Lamp")
    assert label == "Strong"

def test_repeated_chars_flagged():
    _, _, issues = rate("aaaa1111BBBB!!")
    assert any("repeating" in i for i in issues)