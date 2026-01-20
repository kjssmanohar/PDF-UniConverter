"""
PDF-UniConverter: A comprehensive PDF utility tool for converting, compressing, 
merging, and splitting PDFs.
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .converter import Converter
from .compressor import Compressor
from .merger import Merger
from .splitter import Splitter

__all__ = ["Converter", "Compressor", "Merger", "Splitter"]
