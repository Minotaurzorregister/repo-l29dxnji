"""Comprehensive tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date_format,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_isbn10,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid_standard_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_email_with_subdomain(self):
        assert is_valid_email("user@mail.example.co.uk") is True

    def test_invalid_email_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_email_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_valid_http_url(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https_url(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_url_with_path(self):
        assert is_valid_url("https://example.com/path/to/resource") is True

    def test_valid_url_with_port(self):
        assert is_valid_url("http://example.com:8080") is True

    def test_invalid_url_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_url_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False


class TestIsValidIpv4:
    def test_valid_ip(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_valid_ip_zeroes(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_valid_ip_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_ip_too_high(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_invalid_ip_three_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_invalid_ip_leading_zero(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_invalid_ip_letters(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False

    def test_invalid_ip_five_octets(self):
        assert is_valid_ipv4("1.2.3.4.5") is False


class TestIsValidPhone:
    def test_valid_plain_number(self):
        assert is_valid_phone("1234567890") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+1 234 567 8901") is True

    def test_valid_with_parentheses(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_too_long(self):
        assert is_valid_phone("1234567890123456") is False

    def test_invalid_with_letters(self):
        assert is_valid_phone("123-abc-7890") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("MyP@ssw0rd") is True

    def test_weak_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_weak_no_uppercase(self):
        assert is_strong_password("myp@ssw0rd") is False

    def test_weak_no_lowercase(self):
        assert is_strong_password("MYP@SSW0RD") is False

    def test_weak_no_digit(self):
        assert is_strong_password("MyP@ssword") is False

    def test_weak_no_special(self):
        assert is_strong_password("MyPassw0rd") is False

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4) is True


class TestIsValidHexColor:
    def test_valid_six_digit(self):
        assert is_valid_hex_color("#ff0000") is True

    def test_valid_three_digit(self):
        assert is_valid_hex_color("#f00") is True

    def test_valid_uppercase(self):
        assert is_valid_hex_color("#FF0000") is True

    def test_invalid_no_hash(self):
        assert is_valid_hex_color("ff0000") is False

    def test_invalid_wrong_length(self):
        assert is_valid_hex_color("#ff00") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#gggggg") is False


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_number(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_invalid_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_invalid_too_long(self):
        assert is_valid_credit_card("41111111111111111111") is False

    def test_invalid_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklmnop") is False


class TestIsValidIsbn10:
    def test_valid_isbn(self):
        assert is_valid_isbn10("0306406152") is True

    def test_valid_isbn_with_x(self):
        assert is_valid_isbn10("007462542X") is True

    def test_valid_isbn_with_dashes(self):
        assert is_valid_isbn10("0-306-40615-2") is True

    def test_invalid_isbn_wrong_check(self):
        assert is_valid_isbn10("0306406153") is False

    def test_invalid_isbn_wrong_length(self):
        assert is_valid_isbn10("03064061") is False

    def test_invalid_isbn_bad_char(self):
        assert is_valid_isbn10("030640615A") is False

    def test_invalid_isbn_letter_in_middle(self):
        assert is_valid_isbn10("030A406152") is False


class TestIsValidDateFormat:
    def test_valid_iso_date(self):
        assert is_valid_date_format("2024-01-15") is True

    def test_invalid_iso_date(self):
        assert is_valid_date_format("2024-13-15") is False

    def test_valid_us_date(self):
        assert is_valid_date_format("01/15/2024", fmt="MM/DD/YYYY") is True

    def test_invalid_us_date(self):
        assert is_valid_date_format("13/15/2024", fmt="MM/DD/YYYY") is False

    def test_valid_eu_date(self):
        assert is_valid_date_format("15.01.2024", fmt="DD.MM.YYYY") is True

    def test_invalid_eu_date(self):
        assert is_valid_date_format("15.13.2024", fmt="DD.MM.YYYY") is False

    def test_unsupported_format(self):
        with pytest.raises(ValueError):
            is_valid_date_format("2024/01/15", fmt="YYYY/MM/DD")

    def test_wrong_format_string(self):
        assert is_valid_date_format("01-15-2024") is False

    def test_invalid_day_zero(self):
        assert is_valid_date_format("2024-01-00") is False
