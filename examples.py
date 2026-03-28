# Example functions to test the AI Test Generator

EXAMPLE_1_SIMPLE = """
def divide(a, b):
    \"\"\"Divide a by b and return the result.\"\"\"
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
"""

EXAMPLE_2_STRING = """
def format_username(username: str) -> str:
    \"\"\"Format a username: strip whitespace, lowercase, replace spaces with underscores.\"\"\"
    if not username or not isinstance(username, str):
        raise ValueError("Username must be a non-empty string")
    return username.strip().lower().replace(" ", "_")
"""

EXAMPLE_3_LIST = """
def find_duplicates(items: list) -> list:
    \"\"\"Return a list of duplicate values found in the input list.\"\"\"
    if not isinstance(items, list):
        raise TypeError("Input must be a list")
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)
"""

EXAMPLE_4_API = """
def calculate_discount(price: float, discount_percent: float) -> float:
    \"\"\"Calculate the final price after applying a discount percentage.\"\"\"
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    discount_amount = price * (discount_percent / 100)
    return round(price - discount_amount, 2)
"""

EXAMPLE_5_AMAZON = """
def validate_notification_payload(user_id: str, message: str, notification_type: str) -> bool:
    \"\"\"Validate a push notification payload before sending to Amazon Music users.\"\"\"
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id")
    if not message or len(message) > 500:
        raise ValueError("Message must be between 1 and 500 characters")
    if notification_type not in ["promotional", "transactional", "reminder"]:
        raise ValueError("Invalid notification type")
    return True
"""

ALL_EXAMPLES = {
    "divide": EXAMPLE_1_SIMPLE,
    "format_username": EXAMPLE_2_STRING,
    "find_duplicates": EXAMPLE_3_LIST,
    "calculate_discount": EXAMPLE_4_API,
    "validate_notification": EXAMPLE_5_AMAZON,
}