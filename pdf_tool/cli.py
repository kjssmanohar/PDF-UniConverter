"""
Command-line interface for PDF-UniConverter tool.
"""

import click
import os
from pathlib import Path
from .converter import Converter
from .compressor import Compressor
from .merger import Merger
from .splitter import Splitter


@click.group()
def main():
    """PDF-UniConverter: A comprehensive PDF utility tool."""
    pass


@main.group()
def convert():
    """Convert documents to PDF."""
    pass


@convert.command()
@click.argument('doc_path', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output PDF path')
def doc(doc_path, output):
    """Convert DOC/DOCX file to PDF."""
    try:
        converter = Converter()
        if doc_path.lower().endswith('.docx'):
            result = converter.docx_to_pdf(doc_path, output)
        else:
            result = converter.doc_to_pdf(doc_path, output)
        click.echo(f"✓ Document converted successfully to {result}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@convert.command()
@click.argument('doc_paths', nargs=-1, type=click.Path(exists=True), required=True)
@click.option('--output-dir', '-o', type=click.Path(), help='Output directory')
def batch(doc_paths, output_dir):
    """Convert multiple DOC/DOCX files to PDF."""
    try:
        converter = Converter()
        results = converter.batch_convert_docs(list(doc_paths), output_dir)
        
        click.echo(f"✓ Batch conversion completed!")
        click.echo(f"  Successful: {len(results['successful'])}/{results['total']}")
        
        if results['successful']:
            click.echo("\n✓ Converted files:")
            for item in results['successful']:
                click.echo(f"  • {os.path.basename(item['input'])} → {os.path.basename(item['output'])}")
        
        if results['failed']:
            click.echo(f"\n✗ Failed files ({len(results['failed'])}):")
            for item in results['failed']:
                click.echo(f"  • {os.path.basename(item['input'])}: {item['error']}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@main.group()
def compress():
    """Compress PDF files."""
    pass


@compress.command()
@click.argument('pdf_path', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output PDF path')
@click.option('--level', '-l', type=click.Choice(['low', 'medium', 'high']), 
              default='medium', help='Compression level')
def pdf(pdf_path, output, level):
    """Compress a PDF file."""
    try:
        compressor = Compressor()
        result = compressor.compress_pdf(pdf_path, output, level)
        
        if output:
            stats = compressor.get_compression_stats(pdf_path, result)
            click.echo(f"✓ PDF compressed successfully to {result}")
            click.echo(f"  Original: {stats['original_size_mb']} MB")
            click.echo(f"  Compressed: {stats['compressed_size_mb']} MB")
            click.echo(f"  Reduction: {stats['reduction_percentage']}%")
        else:
            click.echo(f"✓ PDF compressed successfully to {result}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@compress.command()
@click.argument('pdf_paths', nargs=-1, type=click.Path(exists=True), required=True)
@click.option('--output-dir', '-o', type=click.Path(), help='Output directory')
@click.option('--level', '-l', type=click.Choice(['low', 'medium', 'high']), 
              default='medium', help='Compression level')
def batch(pdf_paths, output_dir, level):
    """Compress multiple PDF files."""
    try:
        compressor = Compressor()
        results = compressor.compress_multiple_pdfs(list(pdf_paths), output_dir, level)
        click.echo(f"✓ {len(results)} PDFs compressed successfully")
        for result in results:
            click.echo(f"  - {result}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@main.group()
def merge():
    """Merge PDF files."""
    pass


@merge.command()
@click.argument('pdf_paths', nargs=-1, type=click.Path(exists=True), required=True)
@click.option('--output', '-o', type=click.Path(), required=True, help='Output PDF path')
def pdf(pdf_paths, output):
    """Merge multiple PDF files."""
    try:
        merger = Merger()
        result = merger.merge_pdfs(list(pdf_paths), output)
        info = merger.get_merge_info(list(pdf_paths))
        
        click.echo(f"✓ PDFs merged successfully to {result}")
        click.echo(f"  Files: {info['total_files']}")
        click.echo(f"  Total pages: {info['total_pages']}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@main.group()
def split():
    """Split PDF files."""
    pass


@split.command()
@click.argument('pdf_path', type=click.Path(exists=True))
@click.option('--output-dir', '-o', type=click.Path(), help='Output directory')
def pages(pdf_path, output_dir):
    """Split PDF into individual pages."""
    try:
        splitter = Splitter()
        results = splitter.split_pdf_by_pages(pdf_path, output_dir)
        click.echo(f"✓ PDF split successfully into {len(results)} pages")
        if len(results) <= 5:
            for result in results:
                click.echo(f"  - {result}")
        else:
            for result in results[:3]:
                click.echo(f"  - {result}")
            click.echo(f"  ... and {len(results) - 3} more files")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@split.command()
@click.argument('pdf_path', type=click.Path(exists=True))
@click.argument('start_page', type=int)
@click.argument('end_page', type=int)
@click.option('--output', '-o', type=click.Path(), help='Output PDF path')
def range(pdf_path, start_page, end_page, output):
    """Extract a range of pages from a PDF."""
    try:
        splitter = Splitter()
        result = splitter.split_pdf_by_range(pdf_path, start_page, end_page, output)
        click.echo(f"✓ Pages {start_page}-{end_page} extracted to {result}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


@main.command()
@click.argument('pdf_path', type=click.Path(exists=True))
def info(pdf_path):
    """Get information about a PDF file."""
    try:
        splitter = Splitter()
        info = splitter.get_pdf_info(pdf_path)
        
        click.echo(f"PDF Information: {info['path']}")
        click.echo(f"  Total pages: {info['total_pages']}")
        click.echo(f"  Size: {info['size_mb']} MB ({info['size_bytes']} bytes)")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)


if __name__ == '__main__':
    main()
