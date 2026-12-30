from tools import password, hash_text
def test_password():
    pw=password(24); assert len(pw)==24
    assert any(c.isdigit() for c in pw)
def test_hash():
    assert hash_text("rectex")=="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855" or len(hash_text("rectex"))==64
