import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from app.core.config import settings
    from app.core.security import verify_password, get_password_hash, create_access_token
    from jose import jwt
except ImportError as e:
    print(f"ImportError: {e}")
    print("Please ensure all dependencies from requirements.txt are installed.")
    sys.exit(1)

def test_config():
    print("Testing Config...")
    assert settings.PROJECT_NAME == "IGI Backend"
    assert settings.API_V1_STR == "/api/v1"
    print("Config OK")

def test_security():
    print("Testing Security...")
    password = "secretpassword"
    hashed = get_password_hash(password)
    assert verify_password(password, hashed)
    assert not verify_password("wrongpassword", hashed)
    
    token = create_access_token(subject="testuser")
    decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert decoded["sub"] == "testuser"
    print("Security OK")

if __name__ == "__main__":
    try:
        test_config()
        test_security()
        print("All tests passed!")
    except Exception as e:
        print(f"Test failed: {e}")
        sys.exit(1)
