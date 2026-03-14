# utils/helpers.py

import re
import time
from typing import Any, Optional

def is_valid_email(email: str) -> bool:
    """
    Check if the given email address is valid.
    
    :param email: Email address to be validated
    :return: True if the email is valid, False otherwise
    """
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_regex, email) is not None

def time_since_epoch() -> int:
    """
    Get the current time in seconds since the epoch.
    
    :return: Current time in seconds since the epoch
    """
    return int(time.time())

def safe_get(dictionary: dict, key: str, default: Optional[Any] = None) -> Any:
    """
    Safely get a value from a dictionary using the specified key.
    
    :param dictionary: Dictionary from which to retrieve the value
    :param key: Key whose value is to be retrieved
    :param default: Default value to return if the key is not found
    :return: Value associated with the key or the default value
    """
    return dictionary.get(key, default)

def truncate_string(value: str, max_length: int = 256) -> str:
    """
    Truncate a string to the specified maximum length.
    
    :param value: String to be truncated
    :param max_length: Maximum length of the truncated string
    :return: Truncated string
    """
    return value[:max_length] + '...' if len(value) > max_length else value

def calculate_percentage(value: float, total: float) -> float:
    """
    Calculate the percentage of a value relative to a total.
    
    :param value: Value to calculate the percentage for
    :param total: Total value to calculate the percentage against
    :return: Percentage of value relative to total
    """
    if total == 0:
        return 0.0
    return (value / total) * 100.0

def format_currency(amount: float) -> str:
    """
    Format a currency amount with two decimal places.
    
    :param amount: Currency amount to be formatted
    :return: Formatted currency amount
    """
    return "{:.2f}".format(amount)