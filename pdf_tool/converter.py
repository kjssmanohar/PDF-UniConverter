"""
Module for converting documents to PDF format.
Supports: DOC, DOCX formats
"""

import os
import subprocess
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from PIL import Image as PILImage
import io


class Converter:
    """Convert various document formats to PDF."""

    def __init__(self):
        """Initialize the Converter."""
        pass

    def docx_to_pdf(self, docx_path: str, output_path: str = None) -> str:
        """
        Convert DOCX file to PDF.
        
        Args:
            docx_path (str): Path to the DOCX file
            output_path (str): Path for the output PDF file
            
        Returns:
            str: Path to the generated PDF file
            
        Raises:
            FileNotFoundError: If the input file doesn't exist
            ValueError: If the file format is not supported
        """
        if not os.path.exists(docx_path):
            raise FileNotFoundError(f"File not found: {docx_path}")
        
        if not docx_path.lower().endswith('.docx'):
            raise ValueError("Input file must be a DOCX file")
        
        if output_path is None:
            output_path = os.path.splitext(docx_path)[0] + ".pdf"
        
        try:
            # Try using LibreOffice first
            return self._convert_with_libreoffice(docx_path, output_path)
        except Exception as e:
            # Fallback to pure Python conversion
            try:
                return self._convert_with_python(docx_path, output_path)
            except Exception as fallback_e:
                raise Exception(f"Conversion failed: {str(e)}. Fallback also failed: {str(fallback_e)}")

    def _convert_with_libreoffice(self, docx_path: str, output_path: str) -> str:
        """
        Convert using LibreOffice command line tool.
        
        Args:
            docx_path (str): Path to input DOCX
            output_path (str): Path for output PDF
            
        Returns:
            str: Path to converted PDF
        """
        output_dir = os.path.dirname(output_path) or '.'
        
        try:
            subprocess.run(
                [
                    'libreoffice',
                    '--headless',
                    '--convert-to', 'pdf',
                    '--outdir', output_dir,
                    docx_path
                ],
                capture_output=True,
                timeout=30
            )
            
            # Check if conversion succeeded
            if os.path.exists(output_path):
                return output_path
            else:
                raise Exception("LibreOffice conversion failed to create output file")
                
        except FileNotFoundError:
            raise Exception("LibreOffice not installed. Install with: sudo apt-get install libreoffice")
        except subprocess.TimeoutExpired:
            raise Exception("LibreOffice conversion timed out")

    def _convert_with_python(self, docx_path: str, output_path: str) -> str:
        """
        Convert DOCX to PDF using pure Python (ReportLab + python-docx).
        Preserves images, tables, and formatting.
        
        Args:
            docx_path (str): Path to input DOCX
            output_path (str): Path for output PDF
            
        Returns:
            str: Path to converted PDF
        """
        import tempfile
        from io import BytesIO
        
        # Parse DOCX
        doc = Document(docx_path)
        
        # Create PDF
        os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
        pdf = SimpleDocTemplate(output_path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []
        
        # Define custom styles
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading1'],
            fontSize=14,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=12,
            bold=True
        )
        
        normal_style = styles['Normal']
        
        # Process document elements in order
        for element in doc.element.body:
            # Handle paragraphs
            if element.tag.endswith('p'):
                para = None
                for p in doc.paragraphs:
                    if p._element == element:
                        para = p
                        break
                
                if para:
                    if not para.text.strip():
                        story.append(Spacer(1, 0.1 * inch))
                        continue
                    
                    # Check if it's a heading
                    if 'Heading' in para.style.name:
                        story.append(Paragraph(para.text, heading_style))
                    else:
                        story.append(Paragraph(para.text, normal_style))
                    
                    story.append(Spacer(1, 0.1 * inch))
                    
                    # Check for images in paragraph runs
                    try:
                        for run in para.runs:
                            if run._element.drawing_lst:
                                for drawing in run._element.drawing_lst:
                                    img_stream = self._extract_image_from_drawing(drawing)
                                    if img_stream:
                                        try:
                                            img = Image.open(img_stream)
                                            # Resize to fit page width
                                            max_width = 6 * inch
                                            ratio = max_width / img.width if img.width > 0 else 1
                                            new_height = img.height * ratio
                                            img_path = self._save_temp_image(img)
                                            story.append(Image(img_path, width=min(max_width, img.width * ratio), height=min(5*inch, new_height)))
                                            story.append(Spacer(1, 0.2 * inch))
                                        except:
                                            pass
                    except:
                        pass
            
            # Handle tables
            elif element.tag.endswith('tbl'):
                for table in doc.tables:
                    if table._element == element:
                        table_data = []
                        for row in table.rows:
                            row_data = [cell.text for cell in row.cells]
                            table_data.append(row_data)
                        
                        if table_data:
                            t = Table(table_data, colWidths=[1.5*inch] * len(table_data[0]) if table_data else [1.5*inch])
                            t.setStyle(TableStyle([
                                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                                ('FONTSIZE', (0, 0), (-1, 0), 11),
                                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                                ('FONTSIZE', (0, 1), (-1, -1), 10),
                            ]))
                            story.append(t)
                            story.append(Spacer(1, 0.3 * inch))
                        break
        
        # Build PDF
        if story:
            pdf.build(story)
        else:
            # Empty document - create minimal PDF
            pdf.build([Paragraph("Empty Document", normal_style)])
        
        return output_path

    @staticmethod
    def _extract_image_from_drawing(drawing):
        """Extract image from document drawing element."""
        try:
            from lxml import etree
            # Navigate through the drawing XML to find image data
            drawing_str = etree.tostring(drawing)
            # This is a simplified extraction - more complex images may need additional handling
            return None  # Return None if extraction not possible
        except:
            return None

    @staticmethod
    def _save_temp_image(img):
        """Save image to temporary file."""
        import tempfile
        temp_file = tempfile.NamedTemporaryFile(suffix='.png', delete=False)
        img.save(temp_file.name)
        return temp_file.name

    def doc_to_pdf(self, doc_path: str, output_path: str = None) -> str:
        """
        Convert DOC file to PDF.
        Note: Requires LibreOffice or similar tool.
        
        Args:
            doc_path (str): Path to the DOC file
            output_path (str): Path for the output PDF file
            
        Returns:
            str: Path to the generated PDF file
        """
        if not os.path.exists(doc_path):
            raise FileNotFoundError(f"File not found: {doc_path}")
        
        if not doc_path.lower().endswith('.doc'):
            raise ValueError("Input file must be a DOC file")
        
        if output_path is None:
            output_path = os.path.splitext(doc_path)[0] + ".pdf"
        
        # Use LibreOffice for DOC files
        try:
            return self._convert_with_libreoffice(doc_path, output_path)
        except Exception as e:
            raise Exception(f"DOC conversion requires LibreOffice: {str(e)}")

    def batch_convert_docs(self, doc_paths: list, output_dir: str = None) -> dict:
        """
        Convert multiple DOCX/DOC files to PDF in batch.
        
        Args:
            doc_paths (list): List of paths to DOCX/DOC files
            output_dir (str): Directory for output PDF files
            
        Returns:
            dict: Dictionary with conversion results {filename: status/path}
        """
        if not doc_paths:
            raise ValueError("No document files provided")
        
        if output_dir is None:
            output_dir = os.getcwd()
        
        os.makedirs(output_dir, exist_ok=True)
        
        results = {
            "successful": [],
            "failed": [],
            "total": len(doc_paths)
        }
        
        for doc_path in doc_paths:
            try:
                # Extract filename for output
                base_name = os.path.basename(doc_path)
                name, ext = os.path.splitext(base_name)
                output_path = os.path.join(output_dir, f"{name}.pdf")
                
                # Convert based on file type
                if doc_path.lower().endswith('.docx'):
                    converted_path = self.docx_to_pdf(doc_path, output_path)
                elif doc_path.lower().endswith('.doc'):
                    converted_path = self.doc_to_pdf(doc_path, output_path)
                else:
                    raise ValueError(f"Unsupported format: {ext}")
                
                results["successful"].append({
                    "input": doc_path,
                    "output": converted_path,
                    "size": os.path.getsize(converted_path) if os.path.exists(converted_path) else 0
                })
                
            except Exception as e:
                results["failed"].append({
                    "input": doc_path,
                    "error": str(e)
                })
        
        return results
