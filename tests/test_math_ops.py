"""Comprehensive tests for math_ops module."""

import math

import pytest

from src.utils.math_ops import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    prime_factors,
    standard_deviation,
    variance,
)


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 1, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)

    def test_equal_min_max(self):
        assert clamp(5, 3, 3) == 3


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3]) == 2.0

    def test_single_element(self):
        assert mean([5]) == 5.0

    def test_negative(self):
        assert mean([-1, 1]) == 0.0

    def test_floats(self):
        assert abs(mean([1.5, 2.5, 3.5]) - 2.5) < 1e-10

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 2, 3]) == 2.0

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([5]) == 5.0

    def test_unsorted(self):
        assert median([3, 1, 2]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestVariance:
    def test_basic(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0

    def test_identical_values(self):
        assert variance([5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            variance([])


class TestStandardDeviation:
    def test_basic(self):
        assert standard_deviation([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5]) == 0.0


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_float_raises(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_numbers(self):
        assert gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_one_zero(self):
        assert lcm(5, 0) == 0

    def test_both_zero(self):
        assert lcm(0, 0) == 0


class TestIsPrime:
    def test_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 97]:
            assert is_prime(p) is True

    def test_not_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10, 15, 25, 35, 49, 100]:
            assert is_prime(n) is False

    def test_negative(self):
        assert is_prime(-7) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_prime(3.5)


class TestPrimeFactors:
    def test_prime(self):
        assert prime_factors(7) == [7]

    def test_composite(self):
        assert prime_factors(12) == [2, 2, 3]

    def test_large(self):
        assert prime_factors(100) == [2, 2, 5, 5]

    def test_power_of_two(self):
        assert prime_factors(16) == [2, 2, 2, 2]

    def test_below_two_raises(self):
        with pytest.raises(ValueError):
            prime_factors(1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            prime_factors(3.5)
