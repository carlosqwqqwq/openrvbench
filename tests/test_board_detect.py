import sys
import os
import pytest
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../scripts')))
import board_detect

def test_read_success():
    with patch('pathlib.Path.read_text', return_value="  mock data  \n"):
        result = board_detect._read('/fake/path')
        assert result == "mock data"

def test_read_exception():
    with patch('pathlib.Path.read_text', side_effect=FileNotFoundError("File not found")):
        result = board_detect._read('/fake/path')
        assert result == ""
