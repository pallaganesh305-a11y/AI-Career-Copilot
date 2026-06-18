import streamlit as st
import plotly.graph_objects as go
import config
from utils import ui_components
from parser.resume_parser import parse_resume
from analyzer.ats_analyzer import ATSAnalyzer

# Page Config
st.set_page_config(
    page_title=f"ATS Score | {config.PAGE_TITLE}",
    page_icon="🎯",
    layout=config.LAYOUT
)

# Inject CSS styles
ui_components.inject_custom_css()

# Header
ui_components.render_page_header(
    title="ATS Score Engine",
    subtitle="Evaluate candidate resumes against specific Job Descriptions with deep analytics.",
    badge="Scoring Engine Live"
)

# Initialize Analyzer
analyzer = ATSAnalyzer()

def get_gauge_color(score: float) -> str:
    """Returns the appropriate hex color for a given score."""
    if score < 50.0:
        return "#EF4444"  # Red
    elif score < 75.0:
        return "#F59E0B"  # Orange
    elif score < 90.0:
        return "#84CC16"  # Light Green
    return "#10B981"  # Green

def render_gauge(score: float) -> None:
    """Renders a Plotly circular gauge chart for the overall ATS score."""
    color = get_gauge_color(score)
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Overall ATS Score", 'font': {'color': "#ffffff", 'size': 24}},
        number={'suffix': "%", 'font': {'color': color, 'size': 50, 'weight': 'bold'}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': color},
            'bgcolor': "rgba(255,255,255,0.05)",
            'borderwidth': 0,
            'steps': [
                {'range': [0, 49.99], 'color': "rgba(239, 68, 68, 0.15)"},
                {'range': [50, 74.99], 'color': "rgba(245, 158, 11, 0.15)"},
                {'range': [75, 89.99], 'color': "rgba(132, 204, 22, 0.15)"},
                {'range': [90, 100], 'color': "rgba(16, 185, 129, 0.15)"}
            ]
        }
    ))
    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "#ffffff", 'family': "Outfit, sans-serif"},
        margin=dict(l=20, r=20, t=50, b=20),
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Main Grid layout for input
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("📝 Job Description & Resume")

col_jd, col_resume = st.columns(2)

with col_jd:
    jd_input = st.text_area("Paste the Target Job Description", height=200, placeholder="Requirements, skills, duties...")

with col_resume:
    resume_file = st.file_uploader("Upload Candidate Resume (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=False)

st.markdown('</div>', unsafe_allow_html=True)

if st.button("Generate ATS Score", key="btn_score"):
    if not jd_input.strip():
        st.error("❌ Please provide a Job Description.")
    elif not resume_file:
        st.error("❌ Please upload a Resume.")
    else:
        with st.spinner("Analyzing semantics, matching keywords, and calculating scores..."):
            try:
                resume_file.seek(0)
                parsed_resume = parse_resume(resume_file, resume_file.name, resume_file.size)
                results = analyzer.analyze(parsed_resume["text"], jd_input, parsed_resume)
                
                # Render Visualizations
                st.markdown("---")
                
                # Top Score Section
                col_gauge, col_bars = st.columns([1, 1])
                
                with col_gauge:
                    st.markdown('<div class="card" style="text-align: center; height: 100%;">', unsafe_allow_html=True)
                    render_gauge(results["overall_score"])
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                with col_bars:
                    st.markdown('<div class="card" style="height: 100%;">', unsafe_allow_html=True)
                    st.subheader("📊 Category Sub-Scores")
                    for cat, data in results["subscores"].items():
                        score_val = data["score"]
                        max_val = data["max"]
                        # Convert to percentage relative to its max for the progress bar
                        percent = min(100, int((score_val / max_val) * 100)) if max_val > 0 else 0
                        
                        st.markdown(f"**{cat}** ({score_val}/{max_val})")
                        st.progress(percent)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Skills & Keywords Extraction Cards
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("🔑 Keyword & Skill Matching")
                
                k_col1, k_col2, k_col3, k_col4 = st.columns(4)
                
                with k_col1:
                    st.markdown("**✔️ Found Skills**")
                    if results["skills_found"]:
                        for s in results["skills_found"]:
                            st.markdown(f"- <span style='color:{config.COLORS['secondary']}'>{s.title()}</span>", unsafe_allow_html=True)
                    else:
                        st.write("None detected.")
                
                with k_col2:
                    st.markdown("**❌ Missing Skills**")
                    if results["skills_missing"]:
                        for s in results["skills_missing"]:
                            st.markdown(f"- <span style='color:{config.COLORS['accent']}'>{s.title()}</span>", unsafe_allow_html=True)
                    else:
                        st.write("Perfect match!")
                        
                with k_col3:
                    st.markdown("**✔️ Found Keywords**")
                    if results["keywords_found"]:
                        for k in list(results["keywords_found"])[:15]:  # Limit display if huge
                            st.markdown(f"- <span style='color:{config.COLORS['secondary']}'>{k}</span>", unsafe_allow_html=True)
                    else:
                        st.write("None detected.")
                        
                with k_col4:
                    st.markdown("**❌ Missing Keywords**")
                    if results["keywords_missing"]:
                        for k in list(results["keywords_missing"])[:15]:
                            st.markdown(f"- <span style='color:{config.COLORS['accent']}'>{k}</span>", unsafe_allow_html=True)
                    else:
                        st.write("Perfect match!")
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Recommendations
                st.markdown('<div class="card" style="border-left: 4px solid #F59E0B;">', unsafe_allow_html=True)
                st.subheader("💡 ATS Recommendations")
                for rec in results["recommendations"]:
                    st.markdown(f"🔹 {rec}")
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")

# Footer
ui_components.render_footer()
