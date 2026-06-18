import streamlit as st
import plotly.graph_objects as go
import config
from utils import ui_components
from parser.resume_parser import parse_resume
from analyzer.skill_extractor import SkillExtractor
from analyzer.keyword_matcher import KeywordMatcher

# Page Config
st.set_page_config(
    page_title=f"Resume Match | {config.PAGE_TITLE}",
    page_icon="🤝",
    layout=config.LAYOUT
)

# Inject CSS styles
ui_components.inject_custom_css()

# Header
ui_components.render_page_header(
    title="Resume Match",
    subtitle="Directly compare a candidate's skills and keywords against the Job Description.",
    badge="Matcher Module"
)

def render_match_gauge(score: float) -> None:
    """Renders a Plotly circular gauge chart for the match percentage."""
    if score < 50.0:
        color = "#EF4444"
    elif score < 75.0:
        color = "#F59E0B"
    elif score < 90.0:
        color = "#84CC16"
    else:
        color = "#10B981"
        
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Match Percentage", 'font': {'color': "#ffffff", 'size': 20}},
        number={'suffix': "%", 'font': {'color': color, 'size': 40, 'weight': 'bold'}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': color},
            'bgcolor': "rgba(255,255,255,0.05)",
            'borderwidth': 0,
        }
    ))
    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "#ffffff", 'family': "Outfit, sans-serif"},
        margin=dict(l=20, r=20, t=50, b=20),
        height=250
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Main Grid layout for input
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("📥 Input Data")

col_jd, col_resume = st.columns(2)

with col_jd:
    jd_input = st.text_area("Target Job Description", height=200, placeholder="Paste JD here...")

with col_resume:
    resume_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])

st.markdown('</div>', unsafe_allow_html=True)

if st.button("Calculate Match", key="btn_match"):
    if not jd_input.strip() or not resume_file:
        st.error("❌ Both Job Description and Resume are required.")
    else:
        with st.spinner("Calculating match..."):
            try:
                # Parse Resume
                resume_file.seek(0)
                parsed_resume = parse_resume(resume_file, resume_file.name, resume_file.size)
                resume_text = parsed_resume["text"]
                
                # Extract Skills & Keywords
                skill_ext = SkillExtractor()
                kw_match = KeywordMatcher()
                
                jd_skills = skill_ext.extract(jd_input)
                resume_skills = skill_ext.extract(resume_text)
                
                skills_found = jd_skills.intersection(resume_skills)
                skills_missing = jd_skills.difference(resume_skills)
                
                kw_results = kw_match.match(resume_text, jd_input)
                kw_found = kw_results["found"]
                kw_missing = kw_results["missing"]
                
                # Calculate percentages
                skill_pct = (len(skills_found) / len(jd_skills) * 100) if jd_skills else 100.0
                kw_pct = (len(kw_found) / (len(kw_found) + len(kw_missing)) * 100) if (len(kw_found) + len(kw_missing)) > 0 else 100.0
                
                overall_match_pct = round((skill_pct + kw_pct) / 2.0, 1)
                
                st.markdown("---")
                
                # Visualizations
                col_gauge, col_bars = st.columns([1, 1])
                
                with col_gauge:
                    st.markdown('<div class="card" style="text-align: center; height: 100%;">', unsafe_allow_html=True)
                    render_match_gauge(overall_match_pct)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                with col_bars:
                    st.markdown('<div class="card" style="height: 100%;">', unsafe_allow_html=True)
                    st.subheader("📊 Match Breakdown")
                    st.markdown(f"**Keyword Match ({int(kw_pct)}%)**")
                    st.progress(int(kw_pct))
                    st.markdown(f"**Skill Match ({int(skill_pct)}%)**")
                    st.progress(int(skill_pct))
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Details Cards
                st.markdown('<div class="card">', unsafe_allow_html=True)
                
                c1, c2, c3, c4 = st.columns(4)
                
                with c1:
                    st.markdown(f"**✔️ Matching Skills ({len(skills_found)})**")
                    for s in skills_found:
                        st.markdown(f"- <span style='color:{config.COLORS['secondary']}'>{s.title()}</span>", unsafe_allow_html=True)
                        
                with c2:
                    st.markdown(f"**❌ Missing Skills ({len(skills_missing)})**")
                    for s in skills_missing:
                        st.markdown(f"- <span style='color:{config.COLORS['accent']}'>{s.title()}</span>", unsafe_allow_html=True)
                        
                with c3:
                    st.markdown(f"**✔️ Found Keywords ({len(kw_found)})**")
                    for k in list(kw_found)[:15]:
                        st.markdown(f"- <span style='color:{config.COLORS['secondary']}'>{k}</span>", unsafe_allow_html=True)
                        
                with c4:
                    st.markdown(f"**❌ Missing Keywords ({len(kw_missing)})**")
                    for k in list(kw_missing)[:15]:
                        st.markdown(f"- <span style='color:{config.COLORS['accent']}'>{k}</span>", unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Recommendations
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("💡 Top Recommendations")
                if skills_missing:
                    st.markdown(f"🔹 **Add missing skills:** {', '.join(list(skills_missing)[:5])}")
                if kw_missing:
                    st.markdown(f"🔹 **Include missing keywords:** {', '.join(list(kw_missing)[:5])}")
                if overall_match_pct >= 80:
                    st.markdown("🔹 **Excellent Match!** Your resume aligns very well with this job description.")
                elif overall_match_pct >= 50:
                    st.markdown("🔹 **Good Match.** Consider tailoring your resume with the missing keywords to improve your chances.")
                else:
                    st.markdown("🔹 **Weak Match.** A significant revision is recommended to align your experience with the job requirements.")
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Match calculation failed: {str(e)}")

# Footer
ui_components.render_footer()
