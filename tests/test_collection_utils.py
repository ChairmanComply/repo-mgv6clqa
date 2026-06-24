"""Comprehensive tests for collection_utils module."""

import pytest

from src.collection_utils import (
    chunk,
    deep_merge,
    flatten,
    frequency,
    group_by,
    invert_dict,
    partition,
    pluck,
    sliding_window,
    unique,
    zip_dicts,
)


# ---------- flatten ----------

class TestFlatten:
    def test_nested(self):
        assert flatten([1, [2, 3], [4, [5]]]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert flatten([]) == []

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_mixed_types(self):
        assert flatten(["a", [1, "b"], [2]]) == ["a", 1, "b", 2]


# ---------- chunk ----------

class TestChunk:
    def test_even_chunks(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_element_chunks(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_chunk_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_zero_size_raises(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], 0)

    def test_negative_size_raises(self):
        with pytest.raises(ValueError):
            chunk([1, 2], -1)


# ---------- unique ----------

class TestUnique:
    def test_duplicates(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique([]) == []

    def test_strings(self):
        assert unique(["a", "b", "a"]) == ["a", "b"]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]


# ---------- deep_merge ----------

class TestDeepMerge:
    def test_simple_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested_merge(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        result = deep_merge(base, override)
        assert result == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_empty_base(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}

    def test_empty_override(self):
        assert deep_merge({"a": 1}, {}) == {"a": 1}

    def test_nested_override_with_non_dict(self):
        result = deep_merge({"a": {"x": 1}}, {"a": 5})
        assert result == {"a": 5}


# ---------- invert_dict ----------

class TestInvertDict:
    def test_simple(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_string_values(self):
        assert invert_dict({"x": "y"}) == {"y": "x"}


# ---------- group_by ----------

class TestGroupBy:
    def test_group_by_key(self):
        items = [
            {"type": "a", "val": 1},
            {"type": "b", "val": 2},
            {"type": "a", "val": 3},
        ]
        result = group_by(items, "type")
        assert len(result["a"]) == 2
        assert len(result["b"]) == 1

    def test_missing_key_raises(self):
        items = [{"val": 1}, {"type": "a", "val": 2}]
        with pytest.raises(KeyError, match="missing required key 'type'"):
            group_by(items, "type")

    def test_empty_list(self):
        assert group_by([], "type") == {}


# ---------- pluck ----------

class TestPluck:
    def test_pluck_existing_key(self):
        items = [{"name": "a"}, {"name": "b"}]
        assert pluck(items, "name") == ["a", "b"]

    def test_pluck_missing_key(self):
        items = [{"name": "a"}, {"val": "b"}]
        assert pluck(items, "name") == ["a", None]

    def test_empty_list(self):
        assert pluck([], "name") == []


# ---------- partition ----------

class TestPartition:
    def test_even_odd(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        trues, falses = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert trues == [2, 4, 6]
        assert falses == []

    def test_all_false(self):
        trues, falses = partition([1, 3, 5], lambda x: x % 2 == 0)
        assert trues == []
        assert falses == [1, 3, 5]

    def test_empty(self):
        trues, falses = partition([], lambda x: x)
        assert trues == []
        assert falses == []


# ---------- sliding_window ----------

class TestSlidingWindow:
    def test_basic_window(self):
        assert sliding_window([1, 2, 3, 4, 5], 3) == [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

    def test_window_equals_list(self):
        assert sliding_window([1, 2, 3], 3) == [[1, 2, 3]]

    def test_window_larger_than_list(self):
        assert sliding_window([1, 2], 5) == []

    def test_single_element_window(self):
        assert sliding_window([1, 2, 3], 1) == [[1], [2], [3]]

    def test_zero_size_raises(self):
        with pytest.raises(ValueError):
            sliding_window([1, 2], 0)


# ---------- zip_dicts ----------

class TestZipDicts:
    def test_overlapping_keys(self):
        result = zip_dicts({"a": 1, "b": 2}, {"a": 3, "c": 4})
        assert result["a"] == [1, 3]
        assert result["b"] == [2, None]
        assert result["c"] == [None, 4]

    def test_empty(self):
        assert zip_dicts() == {}

    def test_single_dict(self):
        result = zip_dicts({"a": 1})
        assert result == {"a": [1]}


# ---------- frequency ----------

class TestFrequency:
    def test_basic(self):
        assert frequency([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_empty(self):
        assert frequency([]) == {}

    def test_strings(self):
        assert frequency(["a", "b", "a"]) == {"a": 2, "b": 1}

    def test_single_item(self):
        assert frequency([42]) == {42: 1}
