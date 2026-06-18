import streamlit as st
import plotly.express as px
import config
from utils import ui_components

# Page Config
st.set_page_config(
    page_title=f"Dashboard | {config.PAGE_TITLE}",
    page_icon="📊",
    layout=config.LAYOUT
)

# Inject CSS styles
ui_components.inject_custom_css()

# Header
ui_components.render_page_header(
    title="Talent Analytics Dashboard",
    subtitle="Real-time insights on parsed resumes, match quality, and ingestion pipeline.",
    badge="Ingestion Live"
)

# KPI Cards data
kpi_data = [
    {"label": "Total Resumes Ingested", "value": "1,248", "class": "primary"},
    {"label": "Success Ingestion Rate", "value": "98.4%", "class": "emerald"},
    {"label": "Average ATS Match Score", "value": "74.2/100", "class": "pink"}
]

# Render KPIs
ui_components.render_kpi_cards(kpi_data)

# Grid for visual charts
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📈 Resume Parsing Volume (Last 7 Days)")
    
    # Mock data for parsing history
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    counts = [120, 150, 180, 220, 190, 80, 95]
    
    fig1 = px.line(
        x=days, 
        y=counts, 
        labels={'x': 'Day of Week', 'y': 'Resumes Processed'},
        template=config.PLOTLY_TEMPLATE
    )
    # Customize layout to match our theme colors
    fig1.update_traces(line_color=config.COLORS['primary'], line_width=3)
    fig1.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)'),
    )
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🎯 Candidate Score Distribution")
    
    # Mock scores
    scores = ["90-100", "80-89", "70-79", "60-69", "Under 60"]
    volume = [150, 340, 420, 218, 120]
    
    fig2 = px.bar(
        x=scores,
        y=volume,
        labels={'x': 'Match Score Bracket', 'y': 'Number of Candidates'},
        template=config.PLOTLY_TEMPLATE,
        color_discrete_sequence=[config.COLORS['secondary']]
    )
    fig2.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)'),
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Additional Stats row
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("🔍 Top Identified Professional Skills")

skill_col1, skill_col2, skill_col3, skill_col4 = st.columns(4)
skills = [
    ("Python / Go", "82% of resumes"),
    ("Cloud (AWS/GCP)", "64% of resumes"),
    ("React / Next.js", "55% of resumes"),
    ("Machine Learning", "41% of resumes")
]

for idx, (skill_name, count_str) in enumerate(skills):
    with [skill_col1, skill_col2, skill_col3, skill_col4][idx]:
        st.markdown(
            f"""
            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05); padding: 16px; border-radius: 8px;">
                <h4 style="margin: 0; color: #ffffff;">{skill_name}</h4>
                <p style="margin: 4px 0 0 0; color: {config.COLORS['muted']}; font-size: 0.9rem;">{count_str}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
st.markdown('</div>', unsafe_allow_html=True)

# Footer
ui_components.render_footer()
