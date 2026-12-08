from login_validation_fix import validate_login


def test_empty_password_is_rejected():
    result = validate_login("test_user", "")

    assert result["success"] is False
    assert result["status_code"] == 400
    assert result["message"] == "Password is required"


def test_valid_credentials_pass_input_validation():
    result = validate_login("test_user", "StrongPassword123")

    assert result["success"] is True
    assert result["status_code"] == 200


def test_empty_username_is_rejected():
    result = validate_login("", "StrongPassword123")

    assert result["success"] is False
    assert result["status_code"] == 400
