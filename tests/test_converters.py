"""Comprehensive tests for converters module."""

import pytest

from src.utils.converters import (
    binary_to_decimal,
    celsius_to_fahrenheit,
    decimal_to_binary,
    fahrenheit_to_celsius,
    flatten_dict,
    hex_to_rgb,
    int_to_roman,
    kg_to_pounds,
    km_to_miles,
    miles_to_km,
    pounds_to_kg,
    rgb_to_hex,
    roman_to_int,
    unflatten_dict,
)


class TestTemperatureConversion:
    def test_celsius_to_fahrenheit_boiling(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_celsius_to_fahrenheit_freezing(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_celsius_to_fahrenheit_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_fahrenheit_to_celsius_boiling(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_fahrenheit_to_celsius_freezing(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_fahrenheit_to_celsius_negative(self):
        assert fahrenheit_to_celsius(-40) == -40


class TestDistanceConversion:
    def test_km_to_miles(self):
        assert abs(km_to_miles(1) - 0.621371) < 0.0001

    def test_km_to_miles_zero(self):
        assert km_to_miles(0) == 0

    def test_miles_to_km(self):
        assert abs(miles_to_km(1) - 1.60934) < 0.001

    def test_miles_to_km_zero(self):
        assert miles_to_km(0) == 0

    def test_roundtrip_km_miles(self):
        assert abs(miles_to_km(km_to_miles(10)) - 10) < 0.001


class TestWeightConversion:
    def test_kg_to_pounds(self):
        assert abs(kg_to_pounds(1) - 2.20462) < 0.001

    def test_kg_to_pounds_zero(self):
        assert kg_to_pounds(0) == 0

    def test_pounds_to_kg(self):
        assert abs(pounds_to_kg(1) - 0.45359) < 0.001

    def test_pounds_to_kg_zero(self):
        assert pounds_to_kg(0) == 0

    def test_roundtrip_kg_pounds(self):
        assert abs(pounds_to_kg(kg_to_pounds(10)) - 10) < 0.001


class TestHexRgbConversion:
    def test_hex_to_rgb_red(self):
        assert hex_to_rgb("#ff0000") == (255, 0, 0)

    def test_hex_to_rgb_green(self):
        assert hex_to_rgb("#00ff00") == (0, 255, 0)

    def test_hex_to_rgb_blue(self):
        assert hex_to_rgb("#0000ff") == (0, 0, 255)

    def test_hex_to_rgb_shorthand(self):
        assert hex_to_rgb("#f00") == (255, 0, 0)

    def test_hex_to_rgb_no_hash(self):
        assert hex_to_rgb("ff0000") == (255, 0, 0)

    def test_hex_to_rgb_invalid(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#ff00")

    def test_rgb_to_hex_red(self):
        assert rgb_to_hex(255, 0, 0) == "#ff0000"

    def test_rgb_to_hex_white(self):
        assert rgb_to_hex(255, 255, 255) == "#ffffff"

    def test_rgb_to_hex_black(self):
        assert rgb_to_hex(0, 0, 0) == "#000000"

    def test_rgb_to_hex_invalid(self):
        with pytest.raises(ValueError):
            rgb_to_hex(256, 0, 0)

    def test_rgb_to_hex_negative(self):
        with pytest.raises(ValueError):
            rgb_to_hex(-1, 0, 0)


class TestBinaryConversion:
    def test_decimal_to_binary_zero(self):
        assert decimal_to_binary(0) == "0"

    def test_decimal_to_binary_positive(self):
        assert decimal_to_binary(10) == "1010"

    def test_decimal_to_binary_one(self):
        assert decimal_to_binary(1) == "1"

    def test_decimal_to_binary_negative(self):
        assert decimal_to_binary(-5) == "-101"

    def test_decimal_to_binary_type_error(self):
        with pytest.raises(TypeError):
            decimal_to_binary(3.14)

    def test_binary_to_decimal_zero(self):
        assert binary_to_decimal("0") == 0

    def test_binary_to_decimal_positive(self):
        assert binary_to_decimal("1010") == 10

    def test_binary_to_decimal_negative(self):
        assert binary_to_decimal("-101") == -5

    def test_binary_to_decimal_invalid(self):
        with pytest.raises(ValueError):
            binary_to_decimal("12345")

    def test_roundtrip_binary(self):
        assert binary_to_decimal(decimal_to_binary(42)) == 42


class TestFlattenUnflattenDict:
    def test_flatten_simple(self):
        result = flatten_dict({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}

    def test_flatten_nested(self):
        result = flatten_dict({"a": {"b": {"c": 1}}})
        assert result == {"a.b.c": 1}

    def test_flatten_custom_sep(self):
        result = flatten_dict({"a": {"b": 1}}, sep="/")
        assert result == {"a/b": 1}

    def test_flatten_mixed(self):
        result = flatten_dict({"a": 1, "b": {"c": 2, "d": {"e": 3}}})
        assert result == {"a": 1, "b.c": 2, "b.d.e": 3}

    def test_unflatten_simple(self):
        result = unflatten_dict({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}

    def test_unflatten_nested(self):
        result = unflatten_dict({"a.b.c": 1})
        assert result == {"a": {"b": {"c": 1}}}

    def test_unflatten_custom_sep(self):
        result = unflatten_dict({"a/b": 1}, sep="/")
        assert result == {"a": {"b": 1}}

    def test_roundtrip_flatten_unflatten(self):
        original = {"a": 1, "b": {"c": 2, "d": {"e": 3}}}
        assert unflatten_dict(flatten_dict(original)) == original


class TestRomanNumerals:
    def test_roman_to_int_basic(self):
        assert roman_to_int("I") == 1
        assert roman_to_int("V") == 5
        assert roman_to_int("X") == 10

    def test_roman_to_int_compound(self):
        assert roman_to_int("XIV") == 14
        assert roman_to_int("MCMXCIV") == 1994

    def test_roman_to_int_subtractive(self):
        assert roman_to_int("IV") == 4
        assert roman_to_int("IX") == 9
        assert roman_to_int("XL") == 40
        assert roman_to_int("CD") == 400

    def test_roman_to_int_lowercase(self):
        assert roman_to_int("xiv") == 14

    def test_roman_to_int_invalid_char(self):
        with pytest.raises(ValueError):
            roman_to_int("ABC")

    def test_int_to_roman_basic(self):
        assert int_to_roman(1) == "I"
        assert int_to_roman(5) == "V"
        assert int_to_roman(10) == "X"

    def test_int_to_roman_compound(self):
        assert int_to_roman(14) == "XIV"
        assert int_to_roman(1994) == "MCMXCIV"

    def test_int_to_roman_max(self):
        assert int_to_roman(3999) == "MMMCMXCIX"

    def test_int_to_roman_invalid_zero(self):
        with pytest.raises(ValueError):
            int_to_roman(0)

    def test_int_to_roman_invalid_negative(self):
        with pytest.raises(ValueError):
            int_to_roman(-1)

    def test_int_to_roman_invalid_too_large(self):
        with pytest.raises(ValueError):
            int_to_roman(4000)

    def test_roundtrip_roman(self):
        for n in [1, 4, 9, 14, 40, 90, 400, 900, 1994, 3999]:
            assert roman_to_int(int_to_roman(n)) == n
