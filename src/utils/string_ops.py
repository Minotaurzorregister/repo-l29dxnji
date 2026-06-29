"""String utility functions."""

import re
from typing import Dict, List, Optional


def reverse_string(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str, case_sensitive: bool = False) -> bool:
    """Check if a string is a palindrome."""
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', s)
    if not case_sensitive:
        cleaned = cleaned.lower()
    return cleaned == cleaned[::-1]


def count_words(text: str) -> int:
    """Count the number of words in a text."""
    return len(text.split())


def word_frequency(text: str) -> Dict[str, int]:
    """Return a dictionary mapping each word to its frequency."""
    words = text.lower().split()
    freq: Dict[str, int] = {}
    for word in words:
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word."""
    return ' '.join(word.capitalize() for word in text.split())


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length, appending suffix if truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length <= len(suffix):
        return text[:max_length]
    return text[:max_length - len(suffix)] + suffix


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.strip('-')


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase string to snake_case."""
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', name)
    return re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert a snake_case string to camelCase or PascalCase."""
    components = name.split('_')
    if pascal:
        return ''.join(x.capitalize() for x in components)
    return components[0] + ''.join(x.capitalize() for x in components[1:])


def extract_emails(text: str) -> List[str]:
    """Extract all email addresses from text."""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)


def extract_urls(text: str) -> List[str]:
    """Extract all URLs from text."""
    pattern = r'https?://[^\s<>"\'{}|\\^`\[\]]+'
    return re.findall(pattern, text)


def levenshtein_distance(s1: str, s2: str) -> int:
    """Calculate the Levenshtein distance between two strings."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    previous_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]
