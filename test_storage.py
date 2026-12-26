import pytest
from pathlib import Path
from storage import read_numbers_from_file, write_result

def test_read_basic(tmp_path):
    f = tmp_path / "nums.txt"
    f.write_text("5 3 8 1")
    assert read_numbers_from_file(f) == [5, 3, 8, 1]

def test_read_newlines_and_commas(tmp_path):
    f = tmp_path / "nums.txt"
    f.write_text("5\n3, 8\n1")
    assert read_numbers_from_file(f) == [5, 3, 8, 1]

def test_read_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_numbers_from_file(tmp_path / "nope.txt")

def test_read_empty_file(tmp_path):
    f = tmp_path / "empty.txt"
    f.write_text("")
    with pytest.raises(ValueError):
        read_numbers_from_file(f)

def test_read_invalid_number(tmp_path):
    f = tmp_path / "bad.txt"
    f.write_text("5 abc 3")
    with pytest.raises(ValueError):
        read_numbers_from_file(f)

def test_write_result(tmp_path):
    out = tmp_path / "out.txt"
    write_result(out, [1, 2, 3])
    assert out.read_text() == "1 2 3"