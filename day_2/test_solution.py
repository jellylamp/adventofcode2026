import pytest
from pathlib import Path
from solution import part1, part2


def test_part1_example():
    """Run part 1."""
    input_text = Path("example.txt")

    result = part1(input_text, "roygbv")
    assert result == 11

    result = part1(input_text, "vbgyor")
    assert result == 30

    result = part1(input_text, "vvvvvv")
    assert result == 35


def test_part1_example():
    """Run part 1."""
    input_text = Path("input.txt")

    result = part1(input_text, "redacted")
    assert result == 11

def test_part2_example():
    """Run part 2."""
    input_text = Path("example.txt")

    # changes to rvvvbg
    result = part2(input_text, "vrvbvg")
    assert result == 33

    # changes to rvgyyyoooo
    result = part2(input_text, "groovyyoyo")
    assert result == 55

    result = part2(input_text, "roygbvroygbvroygbv")
    assert result == 103

def test_part2_input():
    """Run part 2."""
    input_text = Path("input.txt")
    result = part2(input_text, "redacted")
    assert result == 11