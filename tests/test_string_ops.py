"""Comprehensive tests for string_ops module."""

import pytest

from src.utils.string_ops import (
    camel_to_snake,
    capitalize_words,
    count_words,
    extract_emails,
    extract_urls,
    is_palindrome,
    levenshtein_distance,
    reverse_string,
    slugify,
    snake_to_camel,
    truncate,
    word_frequency,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_case_sensitive(self):
        assert is_palindrome("RaceCar", case_sensitive=True) is False

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True


class TestCountWords:
    def test_basic(self):
        assert count_words("hello world") == 2

    def test_empty(self):
        assert count_words("") == 0

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_multiple_spaces(self):
        assert count_words("hello   world") == 2


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("hello world hello")
        assert result == {"hello": 2, "world": 1}

    def test_with_punctuation(self):
        result = word_frequency("hello, hello! world.")
        assert result == {"hello": 2, "world": 1}

    def test_case_insensitive(self):
        result = word_frequency("Hello HELLO hello")
        assert result == {"hello": 3}

    def test_empty(self):
        assert word_frequency("") == {}


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_truncation_exact(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="--") == "hello w--"

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_negative_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("Hello   World") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_leading_trailing_dashes(self):
        assert slugify("  hello  ") == "hello"


class TestCamelSnakeConversion:
    def test_camel_to_snake_basic(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_to_snake(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_camel_to_snake_multiple(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_snake_to_camel(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_snake_to_pascal(self):
        assert snake_to_camel("snake_case", pascal=True) == "SnakeCase"

    def test_snake_to_camel_single(self):
        assert snake_to_camel("word") == "word"


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact user@example.com") == ["user@example.com"]

    def test_multiple_emails(self):
        text = "a@b.com and c@d.org"
        assert extract_emails(text) == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestExtractUrls:
    def test_single_url(self):
        result = extract_urls("Visit https://example.com today")
        assert result == ["https://example.com"]

    def test_multiple_urls(self):
        text = "http://a.com and https://b.org/path"
        result = extract_urls(text)
        assert result == ["http://a.com", "https://b.org/path"]

    def test_no_urls(self):
        assert extract_urls("no urls here") == []


class TestLevenshteinDistance:
    def test_identical(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("abc", "aXc") == 1

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0

    def test_one_empty(self):
        assert levenshtein_distance("abc", "") == 3

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3

    def test_symmetric(self):
        assert levenshtein_distance("kitten", "sitting") == levenshtein_distance("sitting", "kitten")
