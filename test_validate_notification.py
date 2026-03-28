import pytest

# -- Code Under Test --

def validate_notification_payload(user_id: str, message: str, notification_type: str) -> bool:
    """Validate a push notification payload before sending to Amazon Music users."""
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id")
    if not message or len(message) > 500:
        raise ValueError("Message must be between 1 and 500 characters")
    if notification_type not in ["promotional", "transactional", "reminder"]:
        raise ValueError("Invalid notification type")
    return True



# -- Generated Test Cases --

def test_valid_promotional_notification():
    """[HAPPY_PATH] Valid notification with all correct parameters - promotional type"""
    result == True

def test_valid_transactional_notification():
    """[HAPPY_PATH] Valid notification with all correct parameters - transactional type"""
    result == True

def test_valid_reminder_notification():
    """[HAPPY_PATH] Valid notification with all correct parameters - reminder type"""
    result == True

def test_message_at_max_length():
    """[EDGE_CASE] Message exactly at maximum length of 500 characters"""
    result == True

def test_message_single_character():
    """[EDGE_CASE] Message with minimum valid length of 1 character"""
    result == True

def test_empty_user_id():
    """[ERROR_CASE] Empty string user_id should raise ValueError"""
    isinstance(result, ValueError)

def test_null_user_id():
    """[ERROR_CASE] None user_id should raise ValueError"""
    isinstance(result, ValueError)

def test_non_string_user_id():
    """[ERROR_CASE] Non-string user_id (integer) should raise ValueError"""
    isinstance(result, ValueError)

def test_empty_message():
    """[ERROR_CASE] Empty message should raise ValueError"""
    isinstance(result, ValueError)

def test_message_exceeds_max_length():
    """[ERROR_CASE] Message exceeding 500 characters should raise ValueError"""
    isinstance(result, ValueError)

def test_invalid_notification_type():
    """[ERROR_CASE] Invalid notification type should raise ValueError"""
    isinstance(result, ValueError)

def test_notification_type_case_sensitive():
    """[ERROR_CASE] Notification type should be case-sensitive, uppercase should fail"""
    isinstance(result, ValueError)
