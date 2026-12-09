def validate_login(username: str, password: str) -> dict:
    """Validate login input before authentication."""
    if not username or not username.strip():
        return {
            "success": False,
            "status_code": 400,
            "message": "Username is required",
        }

    if not password:
        return {
            "success": False,
            "status_code": 400,
            "message": "Password is required",
        }

    return {
        "success": True,
        "status_code": 200,
        "message": "Input validation passed",
    }
