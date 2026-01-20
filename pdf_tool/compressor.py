"""
Module for compressing PDF files.
"""

import os
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter


class Compressor:
    """Compress PDF files to reduce file size."""

    def __init__(self):
        """Initialize the Compressor."""
        pass

    def compress_pdf(self, input_path: str, output_path: str = None, 
                    compression_level: str = "medium") -> str:
        """
        Compress a single PDF file.
        
        Args:
            input_path (str): Path to the input PDF file
            output_path (str): Path for the output PDF file
            compression_level (str): Compression level - "low", "medium", "high"
            
        Returns:
            str: Path to the compressed PDF file
            
        Raises:
            FileNotFoundError: If the input file doesn't exist
            ValueError: If the file format is not supported
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
        
        if not input_path.lower().endswith('.pdf'):
            raise ValueError("Input file must be a PDF file")
        
        if compression_level not in ["low", "medium", "high"]:
            raise ValueError("Compression level must be 'low', 'medium', or 'high'")
        
        if output_path is None:
            base_name = os.path.splitext(input_path)[0]
            output_path = f"{base_name}_compressed.pdf"
        
        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            # Add pages with compression
            for page in reader.pages:
                if compression_level == "high":
                    page.compress_content_streams()
                writer.add_page(page)
            
            # Write compressed PDF
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return output_path
            
        except Exception as e:
            raise Exception(f"Error compressing PDF: {str(e)}")

    def compress_multiple_pdfs(self, input_paths: list, output_dir: str = None,
                              compression_level: str = "medium") -> list:
        """
        Compress multiple PDF files.
        
        Args:
            input_paths (list): List of paths to PDF files
            output_dir (str): Directory for output files
            compression_level (str): Compression level - "low", "medium", "high"
            
        Returns:
            list: List of paths to compressed PDF files
        """
        if not input_paths:
            raise ValueError("No PDF files provided")
        
        if output_dir is None:
            output_dir = os.getcwd()
        
        os.makedirs(output_dir, exist_ok=True)
        
        compressed_files = []
        for input_path in input_paths:
            try:
                base_name = os.path.basename(input_path)
                name, ext = os.path.splitext(base_name)
                output_path = os.path.join(output_dir, f"{name}_compressed.pdf")
                
                compressed_path = self.compress_pdf(input_path, output_path, compression_level)
                compressed_files.append(compressed_path)
                
            except Exception as e:
                print(f"Error compressing {input_path}: {str(e)}")
                continue
        
        return compressed_files

    def get_compression_stats(self, input_path: str, output_path: str) -> dict:
        """
        Calculate compression statistics.
        
        Args:
            input_path (str): Path to the original PDF file
            output_path (str): Path to the compressed PDF file
            
        Returns:
            dict: Compression statistics
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Original file not found: {input_path}")
        
        if not os.path.exists(output_path):
            raise FileNotFoundError(f"Compressed file not found: {output_path}")
        
        original_size = os.path.getsize(input_path)
        compressed_size = os.path.getsize(output_path)
        reduction = original_size - compressed_size
        reduction_percentage = (reduction / original_size) * 100 if original_size > 0 else 0
        
        return {
            "original_size_bytes": original_size,
            "compressed_size_bytes": compressed_size,
            "reduction_bytes": reduction,
            "reduction_percentage": round(reduction_percentage, 2),
            "original_size_mb": round(original_size / (1024 * 1024), 2),
            "compressed_size_mb": round(compressed_size / (1024 * 1024), 2),
        }
