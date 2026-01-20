"""
Module for splitting PDF files.
"""

import os
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter


class Splitter:
    """Split PDF files into separate pages or custom ranges."""

    def __init__(self):
        """Initialize the Splitter."""
        pass

    def split_pdf_by_pages(self, input_path: str, output_dir: str = None) -> list:
        """
        Split a PDF into individual page files.
        
        Args:
            input_path (str): Path to the input PDF file
            output_dir (str): Directory for output files
            
        Returns:
            list: List of paths to the split PDF files
            
        Raises:
            FileNotFoundError: If the input file doesn't exist
            ValueError: If the file is not a PDF
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
        
        if not input_path.lower().endswith('.pdf'):
            raise ValueError("Input file must be a PDF file")
        
        if output_dir is None:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_dir = f"{base_name}_split"
        
        os.makedirs(output_dir, exist_ok=True)
        
        try:
            reader = PdfReader(input_path)
            output_files = []
            
            for page_num, page in enumerate(reader.pages, start=1):
                writer = PdfWriter()
                writer.add_page(page)
                
                output_path = os.path.join(output_dir, f"page_{page_num}.pdf")
                
                with open(output_path, 'wb') as output_file:
                    writer.write(output_file)
                
                output_files.append(output_path)
            
            return output_files
            
        except Exception as e:
            raise Exception(f"Error splitting PDF: {str(e)}")

    def split_pdf_by_range(self, input_path: str, start_page: int, end_page: int,
                          output_path: str = None) -> str:
        """
        Extract a range of pages from a PDF.
        
        Args:
            input_path (str): Path to the input PDF file
            start_page (int): Starting page number (1-based)
            end_page (int): Ending page number (1-based, inclusive)
            output_path (str): Path for the output PDF file
            
        Returns:
            str: Path to the output PDF file
            
        Raises:
            FileNotFoundError: If the input file doesn't exist
            ValueError: If page numbers are invalid
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
        
        if not input_path.lower().endswith('.pdf'):
            raise ValueError("Input file must be a PDF file")
        
        if start_page < 1 or end_page < start_page:
            raise ValueError("Invalid page range")
        
        if output_path is None:
            base_name = os.path.splitext(input_path)[0]
            output_path = f"{base_name}_pages_{start_page}_{end_page}.pdf"
        
        try:
            reader = PdfReader(input_path)
            total_pages = len(reader.pages)
            
            if start_page > total_pages or end_page > total_pages:
                raise ValueError(f"PDF has only {total_pages} pages")
            
            writer = PdfWriter()
            
            # Convert 1-based to 0-based indexing
            for page_num in range(start_page - 1, end_page):
                writer.add_page(reader.pages[page_num])
            
            os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Error splitting PDF: {str(e)}")

    def split_pdf_by_custom_ranges(self, input_path: str, ranges: list,
                                   output_dir: str = None) -> list:
        """
        Split a PDF into multiple files based on custom page ranges.
        
        Args:
            input_path (str): Path to the input PDF file
            ranges (list): List of tuples with (start_page, end_page) for each split
            output_dir (str): Directory for output files
            
        Returns:
            list: List of paths to the split PDF files
            
        Example:
            ranges = [(1, 5), (6, 10), (11, 15)]
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
        
        if not input_path.lower().endswith('.pdf'):
            raise ValueError("Input file must be a PDF file")
        
        if not ranges:
            raise ValueError("No page ranges provided")
        
        if output_dir is None:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_dir = f"{base_name}_split"
        
        os.makedirs(output_dir, exist_ok=True)
        
        try:
            output_files = []
            
            for idx, (start_page, end_page) in enumerate(ranges, start=1):
                base_name = os.path.splitext(os.path.basename(input_path))[0]
                output_path = os.path.join(output_dir, 
                                         f"{base_name}_part_{idx}.pdf")
                
                self.split_pdf_by_range(input_path, start_page, end_page, output_path)
                output_files.append(output_path)
            
            return output_files
            
        except Exception as e:
            raise Exception(f"Error splitting PDF by ranges: {str(e)}")

    def get_pdf_info(self, input_path: str) -> dict:
        """
        Get information about a PDF file.
        
        Args:
            input_path (str): Path to the PDF file
            
        Returns:
            dict: Information about the PDF
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
        
        try:
            reader = PdfReader(input_path)
            
            return {
                "path": input_path,
                "total_pages": len(reader.pages),
                "size_bytes": os.path.getsize(input_path),
                "size_mb": round(os.path.getsize(input_path) / (1024 * 1024), 2),
            }
            
        except Exception as e:
            raise Exception(f"Error reading PDF info: {str(e)}")
