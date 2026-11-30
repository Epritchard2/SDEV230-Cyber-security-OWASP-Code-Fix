import hashlib
import hmac
import secrets


def hash_password(password):
    if not isinstance(password, str) or not 1 <= len(password) <= 1024:
        raise ValueError('Password must contain 1-1024 characters')
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 600_000)
    # Save all three parts together: iterations, salt and hash.
    return f'600000${salt.hex()}${digest.hex()}'


def verify_password(password, stored):
    if not isinstance(password, str) or not 1 <= len(password) <= 1024:
        return False
    try:
        count, salt, expected = stored.split('$')
        count = int(count)
        salt, expected = bytes.fromhex(salt), bytes.fromhex(expected)
        if not 600_000 <= count <= 2_000_000 or len(salt) != 16 or len(expected) != 32:
            return False
        digest = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, count)
        return hmac.compare_digest(digest, expected)
    except (AttributeError, ValueError, TypeError):
        return False
