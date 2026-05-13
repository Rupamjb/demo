from app.auth_service import is_authorized


def test_valid_token_is_authorized() -> None:
    assert is_authorized('valid-token') is True


def test_invalid_token_is_rejected() -> None:
    assert is_authorized('invalid-token') is False
