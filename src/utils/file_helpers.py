"""File system helper utility functions."""

import csv
import io
import json
import os
from typing import Any, Dict, List, Optional


def read_json(filepath: str) -> Any:
    """Read and parse a JSON file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv_to_dicts(filepath: str) -> List[Dict[str, str]]:
    """Read a CSV file and return a list of dictionaries."""
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_dicts_to_csv(filepath: str, data: List[Dict[str, Any]], fieldnames: Optional[List[str]] = None) -> None:
    """Write a list of dictionaries to a CSV file."""
    if not data:
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def get_file_extension(filepath: str) -> str:
    """Get the file extension (without the dot)."""
    _, ext = os.path.splitext(filepath)
    return ext.lstrip('.')


def get_file_size(filepath: str) -> int:
    """Get the file size in bytes."""
    return os.path.getsize(filepath)


def ensure_directory(dirpath: str) -> None:
    """Create a directory if it doesn't exist."""
    os.makedirs(dirpath, exist_ok=True)


def list_files(dirpath: str, extension: Optional[str] = None) -> List[str]:
    """List all files in a directory, optionally filtering by extension."""
    if not os.path.isdir(dirpath):
        raise FileNotFoundError(f"Directory not found: {dirpath}")
    files = []
    for entry in os.listdir(dirpath):
        full_path = os.path.join(dirpath, entry)
        if os.path.isfile(full_path):
            if extension is None or entry.endswith(f'.{extension}'):
                files.append(entry)
    return sorted(files)


def parse_csv_string(csv_string: str) -> List[Dict[str, str]]:
    """Parse a CSV-formatted string into a list of dictionaries."""
    reader = csv.DictReader(io.StringIO(csv_string))
    return list(reader)


def safe_read_file(filepath: str, default: str = "") -> str:
    """Read a file, returning a default value if the file doesn't exist."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except (FileNotFoundError, PermissionError):
        return default
