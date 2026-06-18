import streamlit as st
import config
from utils import ui_components
from parser.resume_parser import parse_resume

# Page Config
st.set_page_config(
    page_title=f"Upload Resume | {config.PAGE_TITLE}",
    page_icon="📤",
    layout=config.LAYOUT
)

# Inject CSS styles
ui_components.inject_custom_css()

# Header
ui_components.render_page_header(
    title="Upload Candidate Resumes",
    subtitle="Ingest and parse candidate documents into structured text metrics.",
    badge="Resume Parser Active"
)

# Upload Form Box
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("📁 Select Files for Ingestion")

uploaded_files = st.file_uploader(
    label="Drag and drop resumes here or click to browse",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

st.markdown('</div>', unsafe_allow_html=True)

if uploaded_files:
    for index, uploaded_file in enumerate(uploaded_files):
        st.markdown(f'<div class="card" id="resume_card_{index}">', unsafe_allow_html=True)
        st.subheader(f"📄 Document #{index + 1}: {uploaded_file.name}")
        
        try:
            # Parse the resume file
            # uploaded_file behaves as a file-like object (BytesIO)
            # Reset seek position just in case
            uploaded_file.seek(0)
            parsed_data = parse_resume(uploaded_file, uploaded_file.name, uploaded_file.size)
            
            # Display metadata metrics in clean layout columns
            col1, col2, col3, col4, col5 = st.columns(5)
            with col1:
                st.markdown(f"**File Name**<br><span style='color:{config.COLORS['primary']}; font-weight:600;'>{parsed_data['filename']}</span>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"**File Size**<br><span style='color:{config.COLORS['primary']}; font-weight:600;'>{parsed_data['size_str']}</span>", unsafe_allow_html=True)
            with col3:
                st.markdown(f"**Number of Pages**<br><span style='color:{config.COLORS['primary']}; font-weight:600;'>{parsed_data['page_count']}</span>", unsafe_allow_html=True)
            with col4:
                st.markdown(f"**Number of Characters**<br><span style='color:{config.COLORS['primary']}; font-weight:600;'>{parsed_data['char_count']}</span>", unsafe_allow_html=True)
            with col5:
                st.markdown(f"**Number of Words**<br><span style='color:{config.COLORS['primary']}; font-weight:600;'>{parsed_data['word_count']}</span>", unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Scrollable preview of extracted text
            st.markdown("**Extracted Text Preview**", unsafe_allow_html=True)
            st.text_area(
                label=f"Scrollable content preview for {uploaded_file.name}",
                value=parsed_data["text"],
                height=250,
                key=f"text_preview_{index}",
                disabled=True,
                label_visibility="collapsed"
            )
            
            st.success("✔️ Ingested & parsed successfully.")
            
        except Exception as e:
            st.error(f"❌ Error parsing **{uploaded_file.name}**: {str(e)}")
            
        st.markdown('</div>', unsafe_allow_html=True)

# Guidance tips card
st.markdown(
    f"""
    <div class="card" style="border-left: 4px solid {config.COLORS['primary']};">
        <h4 style="margin-top:0; color: #ffffff;">💡 Ingestion Guide</h4>
        <ul style="color: {config.COLORS['muted']}; padding-left: 20px; line-height: 1.6;">
            <li>Ensure PDFs are text-based (not scanned image-only PDFs) for optimal performance.</li>
            <li>Verify document size is under 15MB.</li>
            <li>For high accuracy matching, include full work experience timelines and detail professional skills explicitly.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True
)

# Footer
ui_components.render_footer()
