# PDF-UniConverter

A comprehensive Python utility tool for converting, compressing, merging, and splitting PDF files.

## Features

- **Document to PDF Conversion**: Convert DOCX and DOC files to PDF format
- **PDF Compression**: Compress PDFs with multiple compression levels (low, medium, high)
- **PDF Merging**: Merge multiple PDF files with custom page selection
- **PDF Splitting**: Split PDFs into individual pages or custom ranges

## Installation

### Using pip

```bash
pip install -r requirements.txt
```

### From source

```bash
git clone https://github.com/kjssmanohar/PDF-UniConverter.git
cd PDF-UniConverter
pip install -e .
```

## Quick Start

### As a Library

```python
from pdf_tool import Converter, Compressor, Merger, Splitter

# Convert document to PDF
converter = Converter()
pdf_file = converter.docx_to_pdf("document.docx", "output.pdf")

# Compress PDF
compressor = Compressor()
compressed = compressor.compress_pdf("large.pdf", compression_level="high")

# Merge PDFs
merger = Merger()
merged = merger.merge_pdfs(["file1.pdf", "file2.pdf"], "merged.pdf")

# Split PDF
splitter = Splitter()
pages = splitter.split_pdf_by_pages("document.pdf")
```

### Command Line Interface

```bash
# Convert document to PDF
pdf-tool convert doc input.docx --output output.pdf

# Compress PDF
pdf-tool compress pdf large.pdf --level high

# Merge PDFs
pdf-tool merge pdf file1.pdf file2.pdf file3.pdf --output merged.pdf

# Split PDF into pages
pdf-tool split pages document.pdf --output-dir output/

# Extract page range
pdf-tool split range document.pdf 1 10 --output pages_1_10.pdf

# Get PDF information
pdf-tool info document.pdf
```

## Modules

### Converter (`pdf_tool/converter.py`)

Convert document files to PDF.

**Methods:**
- `docx_to_pdf(docx_path, output_path)` - Convert DOCX to PDF
- `doc_to_pdf(doc_path, output_path)` - Convert DOC to PDF

### Compressor (`pdf_tool/compressor.py`)

Compress PDF files to reduce file size.

**Methods:**
- `compress_pdf(input_path, output_path, compression_level)` - Compress single PDF
- `compress_multiple_pdfs(input_paths, output_dir, compression_level)` - Compress multiple PDFs
- `get_compression_stats(input_path, output_path)` - Get compression statistics

### Merger (`pdf_tool/merger.py`)

Merge multiple PDF files into a single PDF.

**Methods:**
- `merge_pdfs(input_paths, output_path)` - Merge multiple PDFs
- `merge_pdfs_with_order(pdf_dict, output_path)` - Merge with custom page selection
- `get_merge_info(input_paths)` - Get information about PDFs to be merged

### Splitter (`pdf_tool/splitter.py`)

Split PDF files into separate pages or ranges.

**Methods:**
- `split_pdf_by_pages(input_path, output_dir)` - Split into individual pages
- `split_pdf_by_range(input_path, start_page, end_page, output_path)` - Extract page range
- `split_pdf_by_custom_ranges(input_path, ranges, output_dir)` - Split by custom ranges
- `get_pdf_info(input_path)` - Get PDF information

## Examples

See [examples/example_usage.py](examples/example_usage.py) for detailed usage examples.

## Requirements

- Python 3.8+
- PyPDF2 >= 3.0.0
- python-docx >= 0.8.11
- click >= 8.0.0
- reportlab >= 4.0.0

## Testing

```bash
python -m pytest tests/
# or
python -m unittest discover tests/
```

## Project Structure

```
PDF-UniConverter/
├── pdf_tool/                    # Main package
│   ├── __init__.py
│   ├── cli.py                  # Command-line interface
│   ├── converter.py            # Document to PDF conversion
│   ├── compressor.py           # PDF compression
│   ├── merger.py               # PDF merging
│   └── splitter.py             # PDF splitting
├── tests/                       # Test suite
│   └── test_pdf_tool.py
├── examples/                    # Usage examples
│   └── example_usage.py
├── setup.py                     # Package configuration
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the GitHub repository.

---

**Note:** For DOC to PDF conversion, you may need to install LibreOffice on your system:

```bash
# Ubuntu/Debian
sudo apt-get install libreoffice

# macOS
brew install libreoffice

# Windows
Download from https://www.libreoffice.org/download
```

Then, uncomment and configure the subprocess call in the `docx_to_pdf` method.