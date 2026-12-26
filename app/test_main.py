import pytest

from app.main import check_password


@pytest.mark.parametrize(
    "password,expected",
    [
        ("Abcdef1_", True),
        ("Abcdef1_" + "a" * 8, True),
        ("Ab1_", False),
        ("Abcdef1_" + "a" * 9, False),
        ("abcdef1_", False),
        ("ABCDEF1_", False),
        ("Abcdefg_", False),
        ("Abcdef12", False),
        ("Abcdef1-", False),
        ("Abc def1_", False),
        ("", False),
    ],
)
def test_check_password(password: str, expected: bool) -> None:
    assert check_password(password) is expected
