import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest

from greet import greet


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_greet_empty_name_raises():
    with pytest.raises(ValueError):
        greet("")
