"""Comprehensive tests for data_validator module."""

import pytest

from src.data_validator import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    is_valid_uuid,
    sanitize_input,
    validate_range,
)


# ---------- is_valid_email ----------

class TestIsValidEmail:
    def test_standard_email(self):
        assert is_valid_email("user@example.com") is True

    def test_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_email_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_spaces(self):
        assert is_valid_email("user @example.com") is False


# ---------- is_valid_phone ----------

class TestIsValidPhone:
    def test_standard_number(self):
        assert is_valid_phone("1234567890") is True

    def test_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_with_parentheses(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_international_plus(self):
        assert is_valid_phone("+44 20 1234 5678") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_too_long(self):
        assert is_valid_phone("1234567890123456") is False

    def test_with_letters(self):
        assert is_valid_phone("123-ABC-7890") is False


# ---------- is_valid_url ----------

class TestIsValidUrl:
    def test_http_url(self):
        assert is_valid_url("http://example.com") is True

    def test_https_url(self):
        assert is_valid_url("https://example.com/path") is True

    def test_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp_scheme(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


# ---------- is_valid_ip ----------

class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_loopback(self):
        assert is_valid_ip("127.0.0.1") is True

    def test_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_max_values(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_negative(self):
        assert is_valid_ip("-1.0.0.0") is False


# ---------- is_valid_date ----------

class TestIsValidDate:
    def test_valid_date(self):
        assert is_valid_date("2024-01-15") is True

    def test_invalid_date(self):
        assert is_valid_date("2024-13-01") is False

    def test_invalid_format(self):
        assert is_valid_date("01/15/2024") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True

    def test_nonsense(self):
        assert is_valid_date("not-a-date") is False


# ---------- is_strong_password ----------

class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weakpass1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAKPASS1!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!!") is False

    def test_no_special(self):
        assert is_strong_password("WeakPass11") is False


# ---------- is_valid_credit_card ----------

class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_luhn(self):
        assert is_valid_credit_card("4111111111111112") is False

    def test_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcd efgh ijkl mnop") is False


# ---------- is_valid_hex_color ----------

class TestIsValidHexColor:
    def test_six_digit(self):
        assert is_valid_hex_color("#FF5733") is True

    def test_three_digit(self):
        assert is_valid_hex_color("#abc") is True

    def test_lowercase(self):
        assert is_valid_hex_color("#ff5733") is True

    def test_missing_hash(self):
        assert is_valid_hex_color("FF5733") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#ZZZZZZ") is False

    def test_wrong_length(self):
        assert is_valid_hex_color("#FFFF") is False


# ---------- is_valid_uuid ----------

class TestIsValidUuid:
    def test_valid_uuid_v4(self):
        assert is_valid_uuid("550e8400-e29b-41d4-a716-446655440000") is True

    def test_uppercase(self):
        assert is_valid_uuid("550E8400-E29B-41D4-A716-446655440000") is True

    def test_missing_dashes(self):
        assert is_valid_uuid("550e8400e29b41d4a716446655440000") is False

    def test_invalid_chars(self):
        assert is_valid_uuid("550e8400-e29b-41d4-a716-44665544ZZZZ") is False

    def test_wrong_format(self):
        assert is_valid_uuid("not-a-uuid") is False


# ---------- sanitize_input ----------

class TestSanitizeInput:
    def test_ampersand(self):
        assert sanitize_input("a & b") == "a &amp; b"

    def test_angle_brackets(self):
        assert sanitize_input("<script>") == "&lt;script&gt;"

    def test_quotes(self):
        assert sanitize_input('He said "hi"') == "He said &quot;hi&quot;"

    def test_single_quotes(self):
        assert sanitize_input("it's") == "it&#x27;s"

    def test_combined(self):
        result = sanitize_input('<a href="x">&</a>')
        assert "&lt;" in result
        assert "&gt;" in result
        assert "&amp;" in result
        assert "&quot;" in result

    def test_clean_input(self):
        assert sanitize_input("hello world") == "hello world"


# ---------- validate_range ----------

class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 1, 10) is True

    def test_at_min(self):
        assert validate_range(1, 1, 10) is True

    def test_at_max(self):
        assert validate_range(10, 1, 10) is True

    def test_below_range(self):
        assert validate_range(0, 1, 10) is False

    def test_above_range(self):
        assert validate_range(11, 1, 10) is False

    def test_negative_range(self):
        assert validate_range(-5, -10, -1) is True
