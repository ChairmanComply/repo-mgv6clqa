"""Comprehensive tests for file_utils module."""

import json
import os
import tempfile

import pytest

from src.file_utils import (
    ensure_directory,
    file_checksum,
    file_size,
    find_files,
    get_extension,
    list_files,
    read_csv,
    read_json,
    read_lines,
    safe_delete,
    write_csv,
    write_json,
    write_lines,
)


class TestReadWriteJson:
    def test_round_trip(self, tmp_path):
        filepath = str(tmp_path / "test.json")
        data = {"key": "value", "number": 42}
        write_json(filepath, data)
        result = read_json(filepath)
        assert result == data

    def test_nested_data(self, tmp_path):
        filepath = str(tmp_path / "nested.json")
        data = {"a": {"b": [1, 2, 3]}}
        write_json(filepath, data, indent=4)
        result = read_json(filepath)
        assert result == data

    def test_custom_indent(self, tmp_path):
        filepath = str(tmp_path / "indented.json")
        write_json(filepath, {"a": 1}, indent=4)
        with open(filepath) as f:
            content = f.read()
        assert "    " in content


class TestReadWriteCsv:
    def test_round_trip(self, tmp_path):
        filepath = str(tmp_path / "test.csv")
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv(filepath, data)
        result = read_csv(filepath)
        assert result == data

    def test_custom_fieldnames(self, tmp_path):
        filepath = str(tmp_path / "custom.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_csv(filepath, data, fieldnames=["name", "age"])
        result = read_csv(filepath)
        assert result[0]["name"] == "Alice"

    def test_empty_data_raises(self, tmp_path):
        filepath = str(tmp_path / "empty.csv")
        with pytest.raises(ValueError, match="data list is empty"):
            write_csv(filepath, [])


class TestReadWriteLines:
    def test_round_trip(self, tmp_path):
        filepath = str(tmp_path / "lines.txt")
        lines = ["line 1", "line 2", "line 3"]
        write_lines(filepath, lines)
        result = read_lines(filepath)
        assert result == lines

    def test_empty_lines(self, tmp_path):
        filepath = str(tmp_path / "empty.txt")
        write_lines(filepath, [])
        result = read_lines(filepath)
        assert result == []


class TestFileChecksum:
    def test_sha256(self, tmp_path):
        filepath = str(tmp_path / "checksum.txt")
        with open(filepath, "w") as f:
            f.write("hello")
        checksum = file_checksum(filepath, "sha256")
        assert isinstance(checksum, str)
        assert len(checksum) == 64

    def test_md5(self, tmp_path):
        filepath = str(tmp_path / "checksum.txt")
        with open(filepath, "w") as f:
            f.write("hello")
        checksum = file_checksum(filepath, "md5")
        assert len(checksum) == 32

    def test_same_content_same_hash(self, tmp_path):
        f1 = str(tmp_path / "a.txt")
        f2 = str(tmp_path / "b.txt")
        for f in [f1, f2]:
            with open(f, "w") as fh:
                fh.write("identical")
        assert file_checksum(f1) == file_checksum(f2)


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_path):
        new_dir = str(tmp_path / "new" / "nested")
        ensure_directory(new_dir)
        assert os.path.isdir(new_dir)

    def test_existing_directory(self, tmp_path):
        ensure_directory(str(tmp_path))  # should not raise


class TestListFiles:
    def test_list_all(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "b.py").write_text("b")
        files = list_files(str(tmp_path))
        assert len(files) == 2

    def test_filter_extension(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "b.py").write_text("b")
        files = list_files(str(tmp_path), extension=".txt")
        assert len(files) == 1
        assert files[0].endswith(".txt")

    def test_empty_directory(self, tmp_path):
        assert list_files(str(tmp_path)) == []


class TestFileSize:
    def test_file_size(self, tmp_path):
        filepath = str(tmp_path / "sized.txt")
        with open(filepath, "w") as f:
            f.write("12345")
        assert file_size(filepath) == 5


class TestGetExtension:
    def test_txt(self):
        assert get_extension("file.txt") == ".txt"

    def test_tar_gz(self):
        assert get_extension("archive.tar.gz") == ".gz"

    def test_no_extension(self):
        assert get_extension("README") == ""

    def test_hidden_file(self):
        assert get_extension(".gitignore") == ""


class TestSafeDelete:
    def test_delete_existing(self, tmp_path):
        filepath = str(tmp_path / "delete_me.txt")
        with open(filepath, "w") as f:
            f.write("bye")
        assert safe_delete(filepath) is True
        assert not os.path.exists(filepath)

    def test_delete_nonexistent(self):
        assert safe_delete("/tmp/nonexistent_file_xyz_12345.txt") is False


class TestFindFiles:
    def test_find_by_pattern(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        sub = tmp_path / "sub"
        sub.mkdir()
        (sub / "b.txt").write_text("b")
        (sub / "c.py").write_text("c")
        found = find_files(str(tmp_path), "*.txt")
        assert len(found) == 2

    def test_no_matches(self, tmp_path):
        (tmp_path / "a.txt").write_text("a")
        found = find_files(str(tmp_path), "*.xyz")
        assert found == []
