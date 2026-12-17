from cryptography.hazmat.primitives.asymmetric import rsa

LEGACY_KEY_BITS = 1024


def make_test_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=LEGACY_KEY_BITS)
