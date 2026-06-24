"""Tests for shared utilities module."""

import re

from src.shared import (
    EMAIL_PATTERN,
    URL_PATTERN,
    count_frequency,
    deduplicate,
    matches_pattern,
    strip_formatting,
)


class TestEmailPattern:
    def test_matches_standard_email(self):
        assert re.fullmatch(EMAIL_PATTERN, "user@example.com")

    def test_rejects_missing_domain(self):
        assert not re.fullmatch(EMAIL_PATTERN, "user@")

    def test_matches_plus_tag(self):
        assert re.fullmatch(EMAIL_PATTERN, "user+tag@example.com")


class TestUrlPattern:
    def test_matches_https(self):
        assert re.match(URL_PATTERN, "https://example.com")

    def test_matches_http(self):
        assert re.match(URL_PATTERN, "http://example.com/path")

    def test_rejects_ftp(self):
        assert not re.match(URL_PATTERN, "ftp://example.com")


class TestMatchesPattern:
    def test_full_match(self):
        assert matches_pattern(r"^abc$", "abc") is True

    def test_no_match(self):
        assert matches_pattern(r"^abc$", "xyz") is False

    def test_flags(self):
        assert matches_pattern(r"^abc$", "ABC", re.IGNORECASE) is True


class TestDeduplicate:
    def test_removes_duplicates(self):
        assert deduplicate([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_preserves_order(self):
        assert deduplicate([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty(self):
        assert deduplicate([]) == []

    def test_with_key_fn(self):
        assert deduplicate(["a", "A", "b"], key_fn=str.lower) == ["a", "b"]

    def test_strings(self):
        assert deduplicate("abcabc") == ["a", "b", "c"]


class TestCountFrequency:
    def test_basic(self):
        assert count_frequency([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_empty(self):
        assert count_frequency([]) == {}

    def test_strings(self):
        assert count_frequency("aab") == {"a": 2, "b": 1}


class TestStripFormatting:
    def test_strips_whitespace(self):
        assert strip_formatting("a b c") == "abc"

    def test_strips_extra_chars(self):
        assert strip_formatting("(123) 456-7890", "-().") == "1234567890"

    def test_no_extra_chars(self):
        assert strip_formatting("hello") == "hello"

    def test_mixed(self):
        assert strip_formatting("4111 1111 1111 1111", "-") == "4111111111111111"
