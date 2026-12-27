"""
NIRMAAN AI - Full-Width Dominant Hero Section Component
Integrates the assets/images/bengaluru_hero.jpg photograph as the dominant backdrop
across the main viewport with a dark translucent navy gradient overlay and glassmorphic styling.
"""

import base64
import logging
from pathlib import Path
import re
import streamlit as st
from src.config import HERO_IMAGE_PATH, BASE_DIR
from src.database.repository import Repository
from services.search_service import search_reports
from components.civic_assistant import render_civic_assistant


def get_hero_image_b64() -> tuple[str, str]:
    """
    Resolves the hero image relative to project root,
    reads binary data, and returns (mime_type, base64_string).
    If missing, returns ("", "").
    """
    candidates = [
        HERO_IMAGE_PATH,                              # assets/images/bengaluru_hero.jpg
        HERO_IMAGE_PATH.with_suffix(".png"),          # assets/images/bengaluru_hero.png
        HERO_IMAGE_PATH.with_suffix(".jpeg"),
        BASE_DIR / "assets" / "images" / "bengaluru_hero.jpg",
        BASE_DIR / "assets" / "images" / "bengaluru_hero.png"
    ]
    for p in candidates:
        if p.exists() and p.is_file():
            try:
                mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
                with open(p, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode()
                return mime, b64
            except Exception as e:
                logging.warning(f"Failed to read hero image from {p}: {e}")

    logging.warning("Hero background image not found in assets/images/. Using fallback gradient.")
    return "", ""


def get_hero_background_style() -> str:
    """Returns CSS background property with image or dark navy gradient fallback."""
    mime, b64 = get_hero_image_b64()
    if b64:
        return (
            f"background: linear-gradient(135deg, rgba(8, 17, 39, 0.82) 0%, rgba(13, 27, 62, 0.72) 50%, rgba(8, 17, 39, 0.86) 100%), "
            f"url('data:{mime};base64,{b64}') center center / cover no-repeat fixed;"
        )
    return "background: linear-gradient(135deg, #0A1128 0%, #0D1B3E 45%, #0F3854 85%, #052E2B 100%);"


def render_hero(repo: Repository):
    """Renders the full-width dominant hero section matching the approved reference design."""
    mime, b64 = get_hero_image_b64()

    if b64:
        bg_style = f"""
.stApp, div[data-testid="stAppViewContainer"] {{
    background: linear-gradient(135deg, rgba(8, 17, 39, 0.84) 0%, rgba(13, 27, 62, 0.74) 50%, rgba(8, 17, 39, 0.88) 100%), url('data:{mime};base64,{b64}') center center / cover no-repeat fixed !important;
    background-size: cover !important;
    background-position: center center !important;
    background-attachment: fixed !important;
}}
"""
    else:
        bg_style = """
.stApp, div[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0A1128 0%, #0D1B3E 45%, #0F3854 85%, #052E2B 100%) fixed !important;
}
"""

    extra_hero_css = f"""
{bg_style}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) {{
    background: rgba(255, 255, 255, 0.14) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.28) !important;
    border-radius: 12px !important;
    padding: 0.45rem 0.6rem !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3) !important;
    margin-bottom: 1.25rem !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) [data-testid="stHorizontalBlock"] {{
    align-items: center !important;
    gap: 0.5rem !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) div[data-baseweb="input"],
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) div[data-baseweb="base-input"] {{
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    min-height: 42px !important;
    align-items: center !important;
    box-shadow: none !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) div[data-baseweb="input"]:hover {{
    border-color: #94A3B8 !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) div[data-baseweb="input"]:focus-within {{
    border-color: #10B981 !important;
    box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.28) !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input:hover,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input:focus,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input:focus-visible,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input:active,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input:-webkit-autofill {{
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
    font-size: 0.92rem !important;
    font-weight: 500 !important;
    line-height: 1.4 !important;
    min-height: 40px !important;
    padding: 0.45rem 0.75rem !important;
    box-sizing: border-box !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input::placeholder,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) input::-webkit-input-placeholder {{
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) button {{
    background: rgba(255, 255, 255, 0.20) !important;
    border: 1px solid rgba(255, 255, 255, 0.40) !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    min-height: 42px !important;
    height: 42px !important;
    margin: 0 !important;
    transition: all 0.2s ease !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) button p,
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) button span {{
    color: #FFFFFF !important;
}}
div[data-testid="stForm"]:has(input[aria-label="HeroSearch"]) button:hover {{
    background: rgba(255, 255, 255, 0.30) !important;
    border-color: rgba(255, 255, 255, 0.65) !important;
}}
"""
    clean_extra_css = re.sub(r'\n{2,}', '\n', extra_hero_css).strip()
    if hasattr(st, "html"):
        st.html(f"<style>\n{clean_extra_css}\n</style>")
    else:
        st.markdown(f"<style>\n{clean_extra_css}\n</style>", unsafe_allow_html=True)

    # Hero Content Grid (Left Content + Right Civic Assistant)
    col_left, col_right = st.columns([1.35, 1.0], gap="large")

    with col_left:
        # Eyebrow text
        st.markdown(
            """
            <div style="font-size: 0.74rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.14em; color: #2DD4BF; margin-bottom: 0.85rem;">
                CLEANER STREETS · HEALTHIER COMMUNITIES · A BETTER BENGALURU
            </div>
            <div style="font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif; font-size: clamp(2.4rem, 4.4vw, 3.8rem); font-weight: 800; color: #FFFFFF; line-height: 1.12; letter-spacing: -0.03em; margin-bottom: 0.95rem; text-shadow: 0 2px 10px rgba(0,0,0,0.5);">
                A Cleaner Bengaluru<br/>
                <span style="color: #10B981;">Starts Here.</span>
            </div>
            <div style="font-size: 1.05rem; line-height: 1.6; color: #E2E8F0; max-width: 580px; margin-bottom: 1.6rem; text-shadow: 0 1px 4px rgba(0,0,0,0.5);">
                Report waste hotspots, track cleanup progress, and help sanitation teams prioritize locations that need urgent municipal attention.
            </div>
            """,
            unsafe_allow_html=True
        )

        # Translucent Universal Search Bar
        with st.form("hero_search_form"):
            s_col1, s_col2 = st.columns([3.4, 1])
            with s_col1:
                search_q = st.text_input(
                    "HeroSearch",
                    placeholder="Search by report ID (REP-BLR-001), ward, or address...",
                    label_visibility="collapsed"
                )
            with s_col2:
                searched = st.form_submit_button("Search", use_container_width=True)

        if searched and search_q.strip():
            matches = search_reports(search_q.strip(), repo)
            if matches:
                st.success(f"Found {len(matches)} matching report(s):")
                for m in matches[:3]:
                    mc1, mc2 = st.columns([3, 1])
                    with mc1:
                        st.markdown(
                            f"<div style='color:#FFFFFF; font-size:0.86rem;'><strong>{m['report_uid']}</strong> — {m['ward_name']} | <em>{m['status']}</em> ({m['waste_category'].replace('_', ' ')})</div>",
                            unsafe_allow_html=True
                        )
                    with mc2:
                        if st.button("Inspect", key=f"insp_hero_{m['report_uid']}", use_container_width=True):
                            st.session_state["nav_page"] = "Track Report"
                            st.session_state["selected_report_uid"] = m["report_uid"]
                            st.rerun()
            else:
                st.warning(f"No records found matching '{search_q}'. Try 'Koramangala' or 'REP-BLR-001'.")

        st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)

        # Primary and Secondary CTA Buttons
        btn_c1, btn_c2 = st.columns(2)
        with btn_c1:
            if st.button("Report a Garbage Hotspot", key="hero_btn_report", use_container_width=True, type="primary"):
                st.session_state["nav_page"] = "Report Garbage"
                st.rerun()
        with btn_c2:
            if st.button("Explore Live Hotspot Map", key="hero_btn_map", use_container_width=True):
                st.session_state["nav_page"] = "Live Map"
                st.rerun()

        # Transparency Notice distinguishing simulated data from actual municipal records
        st.markdown(
            """
            <div style="margin-top: 1.5rem; padding: 0.75rem 1rem; background: rgba(255, 255, 255, 0.08); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.16); border-radius: 10px; font-size: 0.8rem; color: #E2E8F0;">
                <strong style="color: #2DD4BF;">Civic Decision-Support Protocol:</strong> Reports are evaluated in real time via YOLOv8 multi-class detection and DBSCAN recurrence clustering to optimize municipal collection dispatches. Demonstration records are clearly marked.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_right:
        render_civic_assistant(repo)
