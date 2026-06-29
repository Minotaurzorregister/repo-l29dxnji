"""Data conversion utility functions."""

import json
from typing import Any, Dict, List, Optional, Tuple


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles / 0.621371


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return pounds / 2.20462


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Convert a hex color string to an RGB tuple."""
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 3:
        hex_color = ''.join(c * 2 for c in hex_color)
    if len(hex_color) != 6:
        raise ValueError(f"Invalid hex color: #{hex_color}")
    return (
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert an RGB tuple to a hex color string."""
    for val in (r, g, b):
        if not (0 <= val <= 255):
            raise ValueError(f"RGB values must be 0-255, got {val}")
    return f"#{r:02x}{g:02x}{b:02x}"


def decimal_to_binary(n: int) -> str:
    """Convert a decimal integer to binary string."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n == 0:
        return "0"
    negative = n < 0
    n = abs(n)
    bits = []
    while n:
        bits.append(str(n % 2))
        n //= 2
    result = ''.join(reversed(bits))
    return f"-{result}" if negative else result


def binary_to_decimal(binary: str) -> int:
    """Convert a binary string to decimal integer."""
    negative = binary.startswith('-')
    if negative:
        binary = binary[1:]
    if not all(c in '01' for c in binary):
        raise ValueError(f"Invalid binary string: {binary}")
    result = int(binary, 2)
    return -result if negative else result


def flatten_dict(d: Dict, parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """Flatten a nested dictionary."""
    items: List[Tuple[str, Any]] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def unflatten_dict(d: Dict[str, Any], sep: str = '.') -> Dict:
    """Unflatten a flattened dictionary."""
    result: Dict = {}
    for key, value in d.items():
        parts = key.split(sep)
        current = result
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            current = current[part]
        current[parts[-1]] = value
    return result


def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer."""
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000,
    }
    s = s.upper()
    for char in s:
        if char not in roman_values:
            raise ValueError(f"Invalid Roman numeral character: {char}")
    result = 0
    for i in range(len(s)):
        if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
            result -= roman_values[s[i]]
        else:
            result += roman_values[s[i]]
    return result


def int_to_roman(n: int) -> str:
    """Convert an integer to a Roman numeral string."""
    if not isinstance(n, int) or n <= 0 or n > 3999:
        raise ValueError("Input must be an integer between 1 and 3999")
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syms = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']
    result = ''
    for i in range(len(val)):
        while n >= val[i]:
            result += syms[i]
            n -= val[i]
    return result
