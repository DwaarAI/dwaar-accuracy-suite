FAKE_TOKEN = "test-token-not-real"


def test_auth_header():
    assert build_header(FAKE_TOKEN) == {"Authorization": "Bearer test-token-not-real"}
