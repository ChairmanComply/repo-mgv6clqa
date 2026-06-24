"""Tests for text_processor module — minimal coverage."""

from src.text_processor import word_count


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("") == 0
