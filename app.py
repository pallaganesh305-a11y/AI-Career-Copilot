import streamlit as st
import config
from utils import ui_components

# Page Config (Must be the first Streamlit command)
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT
)

# Inject modern style CSS variables and fonts
ui_components.inject_custom_css()

# Render Header
ui_components.render_page_header(
    title="TalentFlow AI",
    subtitle="Unlock deep resume intelligence with advanced parsing, metrics, and matching.",
    badge="v1.0.0 Stable Release"
)

# Hero / Welcome Section
st.markdown(
    f"""
    <div class="card" style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%); border: 1px solid rgba(255, 255, 255, 0.15);">
        <h2 style="margin-top: 0; color: #ffffff;">Welcome to your AI-powered resume command center.</h2>
        <p style="color: {config.COLORS['muted']}; font-size: 1.1rem; max-width: 800px; line-height: 1.6;">
            TalentFlow AI is a high-performance HR platform designed to transform raw resume documents into structured data. 
            Evaluate talent pipelines, track match scores, and optimize hiring cycles with zero friction.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("## ")

# Dynamic Grid Layout Row 1
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f"""
        <div class="card">
            <h3 style="color: {config.COLORS['primary']}; margin-top:0;">📊 Step 1: Dashboard</h3>
            <p style="color: {config.COLORS['muted']}; min-height: 80px;">
                Review recruitment health, candidate distributions, and recent performance statistics.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Go to Dashboard", key="btn_dash"):
        st.info("👈 Please select 'dashboard' from the sidebar to view the metrics dashboard.")

with col2:
    st.markdown(
        f"""
        <div class="card">
            <h3 style="color: {config.COLORS['secondary']}; margin-top:0;">📤 Step 2: Upload Resumes</h3>
            <p style="color: {config.COLORS['muted']}; min-height: 80px;">
                Upload applicant documents in PDF or DOCX format to parse skills, work history, and contact information instantly.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Upload Resumes", key="btn_upload"):
        st.info("👈 Please select 'upload resume' from the sidebar to upload documents.")

st.write("## ")

# Dynamic Grid Layout Row 2
col3, col4 = st.columns(2)

with col3:
    st.markdown(
        f"""
        <div class="card">
            <h3 style="color: {config.COLORS['accent']}; margin-top:0;">🎯 Step 3: ATS Score Engine</h3>
            <p style="color: {config.COLORS['muted']}; min-height: 80px;">
                Compare candidate resumes against specific Job Descriptions to calculate deep matching scores.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Score Engine", key="btn_score_home"):
        st.info("👈 Please select 'ats score' from the sidebar to score candidates.")

with col4:
    st.markdown(
        f"""
        <div class="card">
            <h3 style="color: #84CC16; margin-top:0;">🤝 Step 4: Resume Match</h3>
            <p style="color: {config.COLORS['muted']}; min-height: 80px;">
                Directly compare a candidate's skills and keywords against the Job Description.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Resume Match", key="btn_match_home"):
        st.info("👈 Please select 'resume match' from the sidebar.")

# Footer
ui_components.render_footer()
