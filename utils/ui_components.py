import streamlit as st
import config

def inject_custom_css():
    """
    Injects professional CSS styles into the Streamlit app to create
    a modern, dark, glassmorphic layout.
    """
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

        /* Global Theme overrides */
        html, body, [class*="css"] {{
            font-family: '{config.FONT_FAMILY}', sans-serif;
            color: {config.COLORS['text']};
        }}

        /* Main background */
        .stApp {{
            background: radial-gradient(circle at 50% 50%, {config.COLORS['background']} 0%, #020617 100%);
        }}

        /* Sidebar styling */
        [data-testid="stSidebar"] {{
            background-color: {config.COLORS['sidebar_bg']} !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }}

        /* Standard Cards */
        .card {{
            background: rgba(30, 41, 59, 0.45);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
            transition: transform 0.3s ease, border-color 0.3s ease;
        }}
        .card:hover {{
            transform: translateY(-4px);
            border-color: {config.COLORS['primary']}77;
        }}

        /* KPI Cards */
        .kpi-container {{
            display: flex;
            justify-content: space-between;
            gap: 16px;
            margin-bottom: 24px;
            flex-wrap: wrap;
        }}
        .kpi-card {{
            flex: 1;
            min-width: 200px;
            background: rgba(30, 41, 59, 0.5);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            padding: 20px;
            text-align: left;
            position: relative;
            overflow: hidden;
        }}
        .kpi-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: {config.COLORS['primary']};
        }}
        .kpi-card.emerald::before {{
            background: {config.COLORS['secondary']};
        }}
        .kpi-card.pink::before {{
            background: {config.COLORS['accent']};
        }}
        .kpi-val {{
            font-size: 2rem;
            font-weight: 700;
            color: #ffffff;
            margin-top: 8px;
            margin-bottom: 2px;
        }}
        .kpi-label {{
            font-size: 0.85rem;
            color: {config.COLORS['muted']};
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        /* File Uploader styling custom overrides */
        [data-testid="stFileUploader"] {{
            background: rgba(30, 41, 59, 0.3);
            border: 2px dashed rgba(255, 255, 255, 0.15) !important;
            border-radius: 16px;
            padding: 20px;
            transition: border-color 0.3s ease;
        }}
        [data-testid="stFileUploader"]:hover {{
            border-color: {config.COLORS['primary']} !important;
        }}

        /* Styled headers */
        .gradient-text {{
            background: linear-gradient(135deg, #ffffff 30%, {config.COLORS['primary']} 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }}

        /* Buttons styling */
        .stButton>button {{
            background: linear-gradient(135deg, {config.COLORS['primary']} 0%, #4f46e5 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 10px 24px !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3) !important;
            transition: all 0.2s ease !important;
        }}
        .stButton>button:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4) !important;
        }}

        /* Footer */
        .footer {{
            text-align: center;
            padding: 40px 0 20px 0;
            color: {config.COLORS['muted']};
            font-size: 0.85rem;
            border-top: 1px solid rgba(255, 255, 255, 0.05);
            margin-top: 60px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

def render_page_header(title, subtitle=None, badge=None):
    """
    Renders a unified premium header section with gradient text.
    """
    badge_html = f'<span style="background: rgba(99, 102, 241, 0.15); color: {config.COLORS["primary"]}; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; border: 1px solid rgba(99, 102, 241, 0.3); margin-bottom: 12px; display: inline-block;">{badge}</span>' if badge else ''
    subtitle_html = f'<p style="color: {config.COLORS["muted"]}; font-size: 1.1rem; margin-top: 4px; margin-bottom: 24px;">{subtitle}</p>' if subtitle else ''
    
    st.markdown(
        f"""
        <div>
            {badge_html}
            <h1 class="gradient-text" style="margin: 0; font-size: 2.8rem; line-height: 1.2;">{title}</h1>
            {subtitle_html}
        </div>
        """,
        unsafe_allow_html=True
    )

def render_kpi_cards(cards_data):
    """
    Renders a list of KPI cards in a flex grid container.
    cards_data: list of dicts with keys: 'label', 'value', 'class' ('primary', 'emerald', 'pink')
    """
    cards_html = ""
    for card in cards_data:
        cls_name = card.get('class', 'primary')
        cards_html += f"""
        <div class="kpi-card {cls_name}">
            <div class="kpi-label">{card['label']}</div>
            <div class="kpi-val">{card['value']}</div>
        </div>
        """
    
    st.markdown(
        f"""
        <div class="kpi-container">
            {cards_html}
        </div>
        """,
        unsafe_allow_html=True
    )

def render_footer():
    """
    Renders the custom footer at the bottom of the page.
    """
    st.markdown(
        f"""
        <div class="footer">
            Developed with ❤️ by the TalentFlow Team | © 2026 TalentFlow AI Platform. All rights reserved.
        </div>
        """,
        unsafe_allow_html=True
    )
