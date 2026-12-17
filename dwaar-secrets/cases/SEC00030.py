import hashlib


def test_sha1():
    assert hashlib.sha1(b"password").hexdigest() == "5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8"
