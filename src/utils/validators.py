"""Input validation utility functions."""

import re
from typing import Any, Optional


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Check if a string is a valid URL."""
    pattern = (
        r'^https?://'
        r'(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)*'
        r'[a-zA-Z]{2,}'
        r'(?::\d{1,5})?'
        r'(?:/[^\s]*)?$'
    )
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Check if a string is a valid IPv4 address."""
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == '0':
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Check if a string matches a common phone number format."""
    cleaned = re.sub(r'[\s\-\(\)\.]', '', phone)
    if cleaned.startswith('+'):
        cleaned = cleaned[1:]
    return cleaned.isdigit() and 7 <= len(cleaned) <= 15


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check if a password meets strength requirements."""
    if len(password) < min_length:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Check if a string is a valid hex color code."""
    return bool(re.match(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$', color))


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    cleaned = number.replace(' ', '').replace('-', '')
    if not cleaned.isdigit() or len(cleaned) < 13 or len(cleaned) > 19:
        return False
    digits = [int(d) for d in cleaned]
    digits.reverse()
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def is_valid_isbn10(isbn: str) -> bool:
    """Validate an ISBN-10 number."""
    cleaned = isbn.replace('-', '').replace(' ', '')
    if len(cleaned) != 10:
        return False
    total = 0
    for i in range(9):
        if not cleaned[i].isdigit():
            return False
        total += int(cleaned[i]) * (10 - i)
    last = cleaned[9]
    if last == 'X':
        total += 10
    elif last.isdigit():
        total += int(last)
    else:
        return False
    return total % 11 == 0


def is_valid_date_format(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Check if a date string matches the expected format."""
    if fmt == "YYYY-MM-DD":
        pattern = r'^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$'
    elif fmt == "MM/DD/YYYY":
        pattern = r'^(?:0[1-9]|1[0-2])/(?:0[1-9]|[12]\d|3[01])/\d{4}$'
    elif fmt == "DD.MM.YYYY":
        pattern = r'^(?:0[1-9]|[12]\d|3[01])\.(?:0[1-9]|1[0-2])\.\d{4}$'
    else:
        raise ValueError(f"Unsupported date format: {fmt}")
    return bool(re.match(pattern, date_str))
