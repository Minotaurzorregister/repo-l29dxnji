"""Comprehensive tests for file_helpers module."""

import json
import os
import tempfile

import pytest

from src.utils.file_helpers import (
    ensure_directory,
    get_file_extension,
    get_file_size,
    list_files,
    parse_csv_string,
    read_csv_to_dicts,
    read_json,
    safe_read_file,
    write_dicts_to_csv,
    write_json,
)


class TestJsonHelpers:
    def test_write_and_read_json(self, tmp_path):
        filepath = str(tmp_path / "data.json")
        data = {"name": "test", "value": 42}
        write_json(filepath, data)
        result = read_json(filepath)
        assert result == data

    def test_write_json_nested(self, tmp_path):
        filepath = str(tmp_path / "nested.json")
        data = {"a": {"b": [1, 2, 3]}}
        write_json(filepath, data)
        result = read_json(filepath)
        assert result == data

    def test_write_json_unicode(self, tmp_path):
        filepath = str(tmp_path / "unicode.json")
        data = {"text": "hello \u00e9\u00e8\u00ea"}
        write_json(filepath, data, indent=4)
        result = read_json(filepath)
        assert result == data

    def test_read_json_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/path/file.json")


class TestCsvHelpers:
    def test_write_and_read_csv(self, tmp_path):
        filepath = str(tmp_path / "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_dicts_to_csv(filepath, data)
        result = read_csv_to_dicts(filepath)
        assert result == data

    def test_write_csv_with_fieldnames(self, tmp_path):
        filepath = str(tmp_path / "data.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_dicts_to_csv(filepath, data, fieldnames=["name", "age"])
        result = read_csv_to_dicts(filepath)
        assert result == [{"name": "Alice", "age": "30"}]

    def test_write_csv_empty_data(self, tmp_path):
        filepath = str(tmp_path / "empty.csv")
        write_dicts_to_csv(filepath, [])
        assert not os.path.exists(filepath)

    def test_parse_csv_string(self):
        csv_string = "name,age\nAlice,30\nBob,25"
        result = parse_csv_string(csv_string)
        assert len(result) == 2
        assert result[0] == {"name": "Alice", "age": "30"}
        assert result[1] == {"name": "Bob", "age": "25"}


class TestFileUtilities:
    def test_get_file_extension_py(self):
        assert get_file_extension("test.py") == "py"

    def test_get_file_extension_tar_gz(self):
        assert get_file_extension("archive.tar.gz") == "gz"

    def test_get_file_extension_no_ext(self):
        assert get_file_extension("Makefile") == ""

    def test_get_file_extension_with_path(self):
        assert get_file_extension("/path/to/file.txt") == "txt"

    def test_get_file_size(self, tmp_path):
        filepath = str(tmp_path / "test.txt")
        with open(filepath, 'w') as f:
            f.write("hello")
        assert get_file_size(filepath) == 5

    def test_ensure_directory_creates(self, tmp_path):
        new_dir = str(tmp_path / "new" / "nested" / "dir")
        assert not os.path.exists(new_dir)
        ensure_directory(new_dir)
        assert os.path.isdir(new_dir)

    def test_ensure_directory_exists(self, tmp_path):
        ensure_directory(str(tmp_path))

    def test_list_files(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "b.py").write_text("b")
        (tmp_path / "c.txt").write_text("c")
        os.mkdir(tmp_path / "subdir")
        result = list_files(str(tmp_path))
        assert "a.txt" in result
        assert "b.py" in result
        assert "c.txt" in result
        assert "subdir" not in result

    def test_list_files_with_extension(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "b.py").write_text("b")
        result = list_files(str(tmp_path), extension="txt")
        assert result == ["a.txt"]

    def test_list_files_nonexistent(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/path")

    def test_safe_read_file(self, tmp_path):
        filepath = str(tmp_path / "test.txt")
        with open(filepath, 'w') as f:
            f.write("content")
        assert safe_read_file(filepath) == "content"

    def test_safe_read_file_missing(self):
        assert safe_read_file("/nonexistent/file.txt") == ""

    def test_safe_read_file_missing_custom_default(self):
        assert safe_read_file("/nonexistent/file.txt", default="N/A") == "N/A"
