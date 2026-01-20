"""
Module for merging multiple PDF files.
"""

import os
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter


class Merger:
    """Merge multiple PDF files into a single PDF."""

    def __init__(self):
        """Initialize the Merger."""
        pass

    def merge_pdfs(self, input_paths: list, output_path: str) -> str:
        """
        Merge multiple PDF files into a single PDF.
        
        Args:
            input_paths (list): List of paths to PDF files to merge
            output_path (str): Path for the output merged PDF file
            
        Returns:
            str: Path to the merged PDF file
            
        Raises:
            FileNotFoundError: If any input file doesn't exist
            ValueError: If no files provided or files are not PDFs
        """
        if not input_paths:
            raise ValueError("No PDF files provided")
        
        if len(input_paths) < 2:
            raise ValueError("At least 2 PDF files are required for merging")
        
        # Validate all input files
        for input_path in input_paths:
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"File not found: {input_path}")
            
            if not input_path.lower().endswith('.pdf'):
                raise ValueError(f"File {input_path} is not a PDF")
        
        try:
            writer = PdfWriter()
            
            # Add pages from all PDFs
            for input_path in input_paths:
                reader = PdfReader(input_path)
                for page in reader.pages:
                    writer.add_page(page)
            
            # Write merged PDF
            os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Error merging PDFs: {str(e)}")

    def merge_pdfs_with_order(self, pdf_dict: dict, output_path: str) -> str:
        """
        Merge PDFs with specific page order from each file.
        
        Args:
            pdf_dict (dict): Dictionary with PDF paths as keys and page ranges as values
                           Example: {"file1.pdf": "1-3,5", "file2.pdf": "all"}
            output_path (str): Path for the output merged PDF file
            
        Returns:
            str: Path to the merged PDF file
        """
        if not pdf_dict:
            raise ValueError("No PDF files provided")
        
        try:
            writer = PdfWriter()
            
            for pdf_path, page_range in pdf_dict.items():
                if not os.path.exists(pdf_path):
                    raise FileNotFoundError(f"File not found: {pdf_path}")
                
                reader = PdfReader(pdf_path)
                total_pages = len(reader.pages)
                
                if page_range.lower() == "all":
                    pages = list(range(total_pages))
                else:
                    pages = self._parse_page_range(page_range, total_pages)
                
                for page_num in pages:
                    if 0 <= page_num < total_pages:
                        writer.add_page(reader.pages[page_num])
            
            # Write merged PDF
            os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Error merging PDFs with order: {str(e)}")

    @staticmethod
    def _parse_page_range(page_range: str, total_pages: int) -> list:
        """
        Parse page range string into list of page indices.
        
        Args:
            page_range (str): Page range string (e.g., "1-3,5,7-9")
            total_pages (int): Total number of pages
            
        Returns:
            list: List of page indices (0-based)
        """
        pages = []
        parts = page_range.split(',')
        
        for part in parts:
            part = part.strip()
            if '-' in part:
                start, end = part.split('-')
                start = int(start.strip()) - 1
                end = int(end.strip())
                pages.extend(range(start, min(end, total_pages)))
            else:
                page_num = int(part) - 1
                if page_num < total_pages:
                    pages.append(page_num)
        
        return sorted(list(set(pages)))

    def get_merge_info(self, input_paths: list) -> dict:
        """
        Get information about PDFs to be merged.
        
        Args:
            input_paths (list): List of paths to PDF files
            
        Returns:
            dict: Information about the PDFs
        """
        info = {
            "total_files": len(input_paths),
            "files": []
        }
        total_pages = 0
        
        for pdf_path in input_paths:
            if os.path.exists(pdf_path):
                reader = PdfReader(pdf_path)
                page_count = len(reader.pages)
                total_pages += page_count
                
                info["files"].append({
                    "path": pdf_path,
                    "pages": page_count,
                    "size_mb": round(os.path.getsize(pdf_path) / (1024 * 1024), 2)
                })
        
        info["total_pages"] = total_pages
        return info
