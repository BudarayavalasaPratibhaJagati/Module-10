from app.security import hash_password, verify_password

def test_password_hashing():
    plain = "mypassword"
    hashed = hash_password(plain)
    assert verify_password(plain, hashed)
    assert not verify_password("wrongpassword", hashed)
