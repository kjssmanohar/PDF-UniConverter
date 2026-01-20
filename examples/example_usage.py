"""
Example usage of PDF-UniConverter library.
"""

from pdf_tool import Converter, Compressor, Merger, Splitter
import os


def example_conversion():
    """Example: Convert images to PDF."""
    print("=== Image to PDF Conversion ===")
    
    converter = Converter()
    
    # Convert single image
    # image_pdf = converter.image_to_pdf("sample.jpg", "output.pdf")
    
    # Convert multiple images
    # images = ["image1.jpg", "image2.jpg", "image3.jpg"]
    # combined_pdf = converter.multiple_images_to_pdf(images, "combined.pdf")
    
    print("Conversion examples (commented out, uncomment to use)")


def example_compression():
    """Example: Compress PDF files."""
    print("=== PDF Compression ===")
    
    compressor = Compressor()
    
    # Compress single PDF
    # compressed = compressor.compress_pdf("large.pdf", compression_level="high")
    # stats = compressor.get_compression_stats("large.pdf", compressed)
    # print(f"Reduction: {stats['reduction_percentage']}%")
    
    # Compress multiple PDFs
    # pdfs = ["file1.pdf", "file2.pdf", "file3.pdf"]
    # results = compressor.compress_multiple_pdfs(pdfs, output_dir="compressed")
    
    print("Compression examples (commented out, uncomment to use)")


def example_merging():
    """Example: Merge multiple PDFs."""
    print("=== PDF Merging ===")
    
    merger = Merger()
    
    # Merge PDFs
    # pdfs = ["file1.pdf", "file2.pdf", "file3.pdf"]
    # merged = merger.merge_pdfs(pdfs, "merged.pdf")
    
    # Merge with custom page selection
    # pdf_dict = {
    #     "file1.pdf": "1-5",
    #     "file2.pdf": "all",
    #     "file3.pdf": "10-20"
    # }
    # merged = merger.merge_pdfs_with_order(pdf_dict, "custom_merged.pdf")
    
    # Get merge information
    # pdfs = ["file1.pdf", "file2.pdf"]
    # info = merger.get_merge_info(pdfs)
    # print(f"Total pages: {info['total_pages']}")
    
    print("Merging examples (commented out, uncomment to use)")


def example_splitting():
    """Example: Split PDF files."""
    print("=== PDF Splitting ===")
    
    splitter = Splitter()
    
    # Get PDF info
    # info = splitter.get_pdf_info("document.pdf")
    # print(f"Pages: {info['total_pages']}")
    
    # Split into individual pages
    # pages = splitter.split_pdf_by_pages("document.pdf")
    
    # Extract range
    # extracted = splitter.split_pdf_by_range("document.pdf", 1, 5, "pages_1_5.pdf")
    
    # Split by custom ranges
    # ranges = [(1, 5), (6, 10), (11, 15)]
    # results = splitter.split_pdf_by_custom_ranges("document.pdf", ranges)
    
    print("Splitting examples (commented out, uncomment to use)")


if __name__ == "__main__":
    print("PDF-UniConverter Examples")
    print("=" * 40)
    
    example_conversion()
    print()
    example_compression()
    print()
    example_merging()
    print()
    example_splitting()
    
    print("\nUncomment the examples in the source code to use them.")
    print("Make sure you have sample PDF/image files in the working directory.")
