"""
PDF-UniConverter Streamlit Web Application
A comprehensive web UI for PDF operations
"""

import streamlit as st
import os
import tempfile
from pathlib import Path
from pdf_tool import Converter, Compressor, Merger, Splitter


# Page configuration
st.set_page_config(
    page_title="PDF-UniConverter",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3em;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 10px;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 30px;
        font-size: 1.1em;
    }
    .feature-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if "uploads" not in st.session_state:
    st.session_state.uploads = {}

# Main header
st.markdown('<div class="main-header">📄 PDF-UniConverter</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Convert • Compress • Merge • Split</div>', unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.markdown("### 🎯 Select Operation")
operation = st.sidebar.radio(
    "Choose an operation",
    ["🔄 Convert", "🗜️ Compress", "🔗 Merge", "✂️ Split", "ℹ️ Info"],
    label_visibility="collapsed"
)

# Create temp directory for outputs
temp_dir = tempfile.gettempdir()
output_dir = os.path.join(temp_dir, "pdf_tool_output")
os.makedirs(output_dir, exist_ok=True)


# ============================================================================
# CONVERT OPERATION
# ============================================================================
if operation == "🔄 Convert":
    st.header("🔄 Convert Document to PDF", divider="blue")
    
    # Choose conversion mode
    conversion_mode = st.radio(
        "Select conversion mode",
        ["Single File", "Batch (Multiple Files)"],
        horizontal=True
    )
    
    if conversion_mode == "Single File":
        # Single file conversion
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("📄 Convert Single Document")
        
        uploaded_doc = st.file_uploader(
            "Upload a document file",
            type=["docx", "doc"],
            key="doc_upload"
        )
        
        if uploaded_doc:
            st.info(f"📋 File: {uploaded_doc.name}")
            st.info(f"📊 Size: {uploaded_doc.size / 1024:.2f} KB")
            
            try:
                # Save uploaded file
                temp_input = os.path.join(temp_dir, uploaded_doc.name)
                with open(temp_input, "wb") as f:
                    f.write(uploaded_doc.getbuffer())
                
                # Convert
                converter = Converter()
                output_file = os.path.join(output_dir, f"{uploaded_doc.name.split('.')[0]}.pdf")
                converter.docx_to_pdf(temp_input, output_file)
                
                # Display result
                st.success("✅ Document converted to PDF successfully!")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    with open(output_file, "rb") as pdf:
                        st.download_button(
                            label="📥 Download PDF",
                            data=pdf.read(),
                            file_name=f"{uploaded_doc.name.split('.')[0]}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                
                with col2:
                    # Show file info
                    if os.path.exists(output_file):
                        pdf_size = os.path.getsize(output_file)
                        st.metric("Output Size", f"{pdf_size / 1024:.2f} KB")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Tip: For DOC/DOCX conversion, ensure the file is valid and not corrupted")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    else:
        # Batch conversion
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        st.subheader("📚 Convert Multiple Documents (Batch)")
        st.info("⚡ Upload multiple DOCX/DOC files and convert them all at once!")
        
        uploaded_docs = st.file_uploader(
            "Upload multiple document files",
            type=["docx", "doc"],
            accept_multiple_files=True,
            key="batch_docs_upload"
        )
        
        if uploaded_docs and len(uploaded_docs) > 0:
            # Display file list
            st.subheader(f"📋 {len(uploaded_docs)} Files Selected")
            
            col1, col2, col3 = st.columns(3)
            total_size = 0
            
            for doc in uploaded_docs:
                total_size += doc.size
            
            with col1:
                st.metric("Total Files", len(uploaded_docs))
            with col2:
                st.metric("Total Size", f"{total_size / (1024*1024):.2f} MB")
            with col3:
                st.metric("Status", "Ready")
            
            # Display file names
            with st.expander("📄 View file list"):
                for idx, doc in enumerate(uploaded_docs, 1):
                    st.write(f"{idx}. {doc.name} ({doc.size / 1024:.1f} KB)")
            
            # Convert button
            if st.button("🚀 Convert All Files", use_container_width=True, type="primary"):
                progress_bar = st.progress(0)
                status_container = st.container()
                
                try:
                    # Save uploaded files
                    temp_inputs = []
                    for doc in uploaded_docs:
                        temp_input = os.path.join(temp_dir, doc.name)
                        with open(temp_input, "wb") as f:
                            f.write(doc.getbuffer())
                        temp_inputs.append(temp_input)
                    
                    # Batch convert
                    converter = Converter()
                    output_dir_batch = os.path.join(output_dir, "batch_conversion")
                    results = converter.batch_convert_docs(temp_inputs, output_dir_batch)
                    
                    # Update progress
                    progress_bar.progress(100)
                    
                    # Display results
                    st.success(f"✅ Conversion Complete!")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("✅ Successful", len(results["successful"]))
                    with col2:
                        st.metric("❌ Failed", len(results["failed"]))
                    with col3:
                        st.metric("📊 Total", results["total"])
                    
                    # Show successful conversions
                    if results["successful"]:
                        st.subheader("✅ Successfully Converted")
                        
                        # Individual file downloads (Mobile-friendly)
                        st.write("**📱 Individual Downloads** (Best for Mobile):")
                        
                        for item in results["successful"]:
                            col1, col2, col3 = st.columns([2, 1, 1])
                            
                            with col1:
                                st.write(f"📄 {os.path.basename(item['input'])}")
                            
                            with col2:
                                st.caption(f"{item['size'] / 1024:.1f} KB")
                            
                            with col3:
                                # Individual download button for each file
                                with open(item['output'], "rb") as pdf:
                                    st.download_button(
                                        label="📥",
                                        data=pdf.read(),
                                        file_name=os.path.basename(item['output']),
                                        mime="application/pdf",
                                        key=f"download_{item['output']}"
                                    )
                        
                        # Option to download all as ZIP
                        st.write("**📦 Bulk Download** (All files in ZIP):")
                        
                        import zipfile
                        import io
                        
                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                            for item in results["successful"]:
                                zip_file.write(item['output'], arcname=os.path.basename(item['output']))
                        
                        zip_buffer.seek(0)
                        st.download_button(
                            label="📥 Download All PDFs (ZIP)",
                            data=zip_buffer.read(),
                            file_name="converted_documents.zip",
                            mime="application/zip",
                            use_container_width=True
                        )
                    
                    # Show failed conversions
                    if results["failed"]:
                        st.subheader("❌ Failed Conversions")
                        for item in results["failed"]:
                            st.error(f"• {os.path.basename(item['input'])}: {item['error']}")
                    
                except Exception as e:
                    progress_bar.progress(0)
                    st.error(f"❌ Batch conversion error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.info("ℹ️ Supported formats: .docx, .doc")


# ============================================================================
# COMPRESS OPERATION
# ============================================================================
elif operation == "🗜️ Compress":
    st.header("🗜️ Compress PDF", divider="green")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_pdf = st.file_uploader("Upload PDF to compress", type=["pdf"], key="compress_upload")
    
    with col2:
        compression_level = st.selectbox(
            "Compression Level",
            ["low", "medium", "high"],
            index=1
        )
    
    if uploaded_pdf:
        try:
            # Save uploaded file
            temp_input = os.path.join(temp_dir, uploaded_pdf.name)
            with open(temp_input, "wb") as f:
                f.write(uploaded_pdf.getbuffer())
            
            # Get original size
            original_size = os.path.getsize(temp_input)
            
            # Compress
            compressor = Compressor()
            output_file = os.path.join(output_dir, f"{uploaded_pdf.name.split('.')[0]}_compressed.pdf")
            compressor.compress_pdf(temp_input, output_file, compression_level)
            
            # Get compressed size and stats
            compressed_size = os.path.getsize(output_file)
            stats = compressor.get_compression_stats(temp_input, output_file)
            
            # Display results
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Original Size", f"{stats['original_size_mb']} MB")
            with col2:
                st.metric("Compressed Size", f"{stats['compressed_size_mb']} MB")
            with col3:
                st.metric("Reduction", f"{stats['reduction_percentage']}%", delta=f"-{stats['reduction_bytes']} bytes")
            with col4:
                st.metric("Level", compression_level.upper())
            
            st.success("✅ PDF compressed successfully!")
            
            with open(output_file, "rb") as pdf:
                st.download_button(
                    label="📥 Download Compressed PDF",
                    data=pdf.read(),
                    file_name=f"{uploaded_pdf.name.split('.')[0]}_compressed.pdf",
                    mime="application/pdf"
                )
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


# ============================================================================
# MERGE OPERATION
# ============================================================================
elif operation == "🔗 Merge":
    st.header("🔗 Merge PDFs", divider="orange")
    
    uploaded_pdfs = st.file_uploader(
        "Upload PDFs to merge (select multiple)",
        type=["pdf"],
        accept_multiple_files=True,
        key="merge_upload"
    )
    
    if uploaded_pdfs and len(uploaded_pdfs) >= 2:
        # Display uploaded PDFs
        st.subheader(f"📋 {len(uploaded_pdfs)} PDFs selected")
        
        col1, col2, col3 = st.columns(3)
        total_pages = 0
        total_size = 0
        
        for i, pdf in enumerate(uploaded_pdfs):
            temp_input = os.path.join(temp_dir, pdf.name)
            with open(temp_input, "wb") as f:
                f.write(pdf.getbuffer())
            
            try:
                splitter = Splitter()
                info = splitter.get_pdf_info(temp_input)
                total_pages += info['total_pages']
                total_size += info['size_bytes']
            except:
                pass
        
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
        with metrics_col1:
            st.metric("Total Files", len(uploaded_pdfs))
        with metrics_col2:
            st.metric("Total Pages", total_pages)
        with metrics_col3:
            st.metric("Total Size", f"{round(total_size / 1024, 2)} KB")
        
        # Merge button
        if st.button("🔗 Merge PDFs", use_container_width=True, type="primary"):
            try:
                temp_inputs = []
                for pdf in uploaded_pdfs:
                    temp_input = os.path.join(temp_dir, pdf.name)
                    with open(temp_input, "wb") as f:
                        f.write(pdf.getbuffer())
                    temp_inputs.append(temp_input)
                
                merger = Merger()
                output_file = os.path.join(output_dir, "merged.pdf")
                merger.merge_pdfs(temp_inputs, output_file)
                
                st.success(f"✅ {len(uploaded_pdfs)} PDFs merged successfully!")
                
                with open(output_file, "rb") as pdf:
                    st.download_button(
                        label="📥 Download Merged PDF",
                        data=pdf.read(),
                        file_name="merged.pdf",
                        mime="application/pdf"
                    )
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    elif uploaded_pdfs:
        st.warning("⚠️ Please upload at least 2 PDFs to merge")


# ============================================================================
# SPLIT OPERATION
# ============================================================================
elif operation == "✂️ Split":
    st.header("✂️ Split PDF", divider="red")
    
    uploaded_pdf = st.file_uploader("Upload PDF to split", type=["pdf"], key="split_upload")
    
    if uploaded_pdf:
        # Save and get info
        temp_input = os.path.join(temp_dir, uploaded_pdf.name)
        with open(temp_input, "wb") as f:
            f.write(uploaded_pdf.getbuffer())
        
        try:
            splitter = Splitter()
            info = splitter.get_pdf_info(temp_input)
            total_pages = info['total_pages']
            
            st.subheader(f"📊 PDF Info: {total_pages} pages")
            
            # Split options
            st.markdown("### ✂️ Choose Split Method")
            
            split_method = st.radio(
                "",
                ["Split into individual pages", "Extract page range"],
                label_visibility="collapsed"
            )
            
            if split_method == "Split into individual pages":
                if st.button("✂️ Split All Pages", use_container_width=True, type="primary"):
                    try:
                        output_file = os.path.join(output_dir, f"{uploaded_pdf.name.split('.')[0]}_split")
                        results = splitter.split_pdf_by_pages(temp_input, output_file)
                        
                        st.success(f"✅ PDF split into {len(results)} pages!")
                        
                        # Create zip file
                        import zipfile
                        import io
                        
                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                            for result_file in results:
                                zip_file.write(result_file, arcname=os.path.basename(result_file))
                        
                        zip_buffer.seek(0)
                        st.download_button(
                            label="📥 Download All Pages (ZIP)",
                            data=zip_buffer.read(),
                            file_name=f"{uploaded_pdf.name.split('.')[0]}_pages.zip",
                            mime="application/zip"
                        )
                        
                        st.info(f"📋 Created {len(results)} PDF files")
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            
            else:  # Extract page range
                col1, col2 = st.columns(2)
                
                with col1:
                    start_page = st.number_input("Start Page", min_value=1, max_value=total_pages, value=1)
                
                with col2:
                    end_page = st.number_input("End Page", min_value=1, max_value=total_pages, value=min(5, total_pages))
                
                if st.button("✂️ Extract Pages", use_container_width=True, type="primary"):
                    try:
                        output_file = os.path.join(output_dir, f"{uploaded_pdf.name.split('.')[0]}_pages_{start_page}_{end_page}.pdf")
                        splitter.split_pdf_by_range(temp_input, start_page, end_page, output_file)
                        
                        st.success(f"✅ Pages {start_page}-{end_page} extracted!")
                        
                        with open(output_file, "rb") as pdf:
                            st.download_button(
                                label="📥 Download Extracted PDF",
                                data=pdf.read(),
                                file_name=f"pages_{start_page}_{end_page}.pdf",
                                mime="application/pdf"
                            )
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


# ============================================================================
# INFO OPERATION
# ============================================================================
elif operation == "ℹ️ Info":
    st.header("ℹ️ PDF Information", divider="violet")
    
    uploaded_pdf = st.file_uploader("Upload PDF to analyze", type=["pdf"], key="info_upload")
    
    if uploaded_pdf:
        temp_input = os.path.join(temp_dir, uploaded_pdf.name)
        with open(temp_input, "wb") as f:
            f.write(uploaded_pdf.getbuffer())
        
        try:
            splitter = Splitter()
            info = splitter.get_pdf_info(temp_input)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("📄 Total Pages", info['total_pages'])
            
            with col2:
                st.metric("💾 File Size", f"{info['size_mb']} MB")
            
            with col3:
                st.metric("📦 Size (bytes)", f"{info['size_bytes']:,}")
            
            st.markdown("---")
            st.subheader("📋 File Details")
            
            info_dict = {
                "File Name": uploaded_pdf.name,
                "Total Pages": info['total_pages'],
                "Size (MB)": f"{info['size_mb']} MB",
                "Size (bytes)": f"{info['size_bytes']:,} bytes",
            }
            
            st.json(info_dict)
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


# Footer
st.markdown("---")
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("""
    <div style="text-align: center; color: #999; font-size: 0.9em;">
    <p>📄 PDF-UniConverter v1.0 | 
    <a href="https://github.com/kjssmanohar/PDF-UniConverter" target="_blank">GitHub</a></p>
    </div>
    """, unsafe_allow_html=True)
