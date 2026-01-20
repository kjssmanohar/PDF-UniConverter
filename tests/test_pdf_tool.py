"""
Test suite for PDF-UniConverter.
"""

import unittest
import os
import tempfile
from pathlib import Path
from pdf_tool import Converter, Compressor, Merger, Splitter


class TestConverter(unittest.TestCase):
    """Test cases for Converter class."""

    def setUp(self):
        """Set up test fixtures."""
        self.converter = Converter()

    def test_converter_initialization(self):
        """Test converter initialization."""
        self.assertIsNotNone(self.converter)

    # Add more test cases as needed


class TestCompressor(unittest.TestCase):
    """Test cases for Compressor class."""

    def setUp(self):
        """Set up test fixtures."""
        self.compressor = Compressor()

    def test_compressor_initialization(self):
        """Test compressor initialization."""
        self.assertIsNotNone(self.compressor)

    # Add more test cases as needed


class TestMerger(unittest.TestCase):
    """Test cases for Merger class."""

    def setUp(self):
        """Set up test fixtures."""
        self.merger = Merger()

    def test_merger_initialization(self):
        """Test merger initialization."""
        self.assertIsNotNone(self.merger)

    def test_parse_page_range(self):
        """Test page range parsing."""
        result = self.merger._parse_page_range("1-3,5,7-9", 10)
        expected = [0, 1, 2, 4, 6, 7, 8]
        self.assertEqual(sorted(result), expected)

    # Add more test cases as needed


class TestSplitter(unittest.TestCase):
    """Test cases for Splitter class."""

    def setUp(self):
        """Set up test fixtures."""
        self.splitter = Splitter()

    def test_splitter_initialization(self):
        """Test splitter initialization."""
        self.assertIsNotNone(self.splitter)

    # Add more test cases as needed


if __name__ == '__main__':
    unittest.main()
