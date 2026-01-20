#!/bin/bash

# PDF-UniConverter Streamlit App Launcher
# Quick start script for the web interface

echo "🚀 Starting PDF-UniConverter Web Application..."
echo ""
echo "📊 Streamlit UI Features:"
echo "  ✅ Image to PDF Conversion"
echo "  ✅ Batch Image to PDF"
echo "  ✅ PDF Compression with stats"
echo "  ✅ Multi-PDF Merge with preview"
echo "  ✅ PDF Page Splitting"
echo "  ✅ PDF Information & Analytics"
echo ""

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Streamlit not found. Installing..."
    pip install streamlit
fi

# Launch the app
cd /workspaces/PDF-UniConverter
streamlit run app.py --server.port=8502 --logger.level=error
