from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="PDF-UniConverter",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A comprehensive PDF utility tool for converting, compressing, merging, and splitting PDFs",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/kjssmanohar/PDF-UniConverter",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyPDF2>=3.0.0",
        "python-docx>=0.8.11",
        "click>=8.0.0",
        "pypdf>=3.0.0",
        "reportlab>=4.0.0",
        "streamlit>=1.28.0",
        "Pillow>=9.0.0",
    ],
    entry_points={
        "console_scripts": [
            "pdf-tool=pdf_tool.cli:main",
        ],
    },
)
