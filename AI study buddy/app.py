"""
AI Study Buddy - Streamlit App
Python Hackathon A.Y. 2026-27
"""

import importlib
import io
import json
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

import assets_svg
importlib.reload(assets_svg)
from assets_svg import (
    BOOKMARK_SVG,
    BUBBLE_ICON_SVG,
    CHART_SVG,
    CLIPBOARD_SVG,
    GAMEPAD_SVG,
    GRAD_CAP_LOGO_SVG,
    HERO_ILLUSTRATION_HTML,
    LIGHTBULB_SVG,
    MIC_HEADER_SVG,
    STAR_ICON_SVG,
    TARGET_ICON_SVG,
    TROPHY_SVG,
    WAVEFORM_LEFT_SVG,
    WAVEFORM_RIGHT_SVG,
)


def _compact(html: str) -> str:
    """Remove leading indentation and blank lines so Markdown never treats HTML/SVG as a code block."""
    return "\n".join(line.strip() for line in html.splitlines() if line.strip())


def render_html(html: str) -> None:
    """Render HTML/SVG cleanly without Markdown treating indented lines as code blocks."""
    st.markdown(_compact(html), unsafe_allow_html=True)
from qa_store import (
    clear_all_qa,
    clear_progress,
    delete_qa,
    detect_topic,
    load_progress,
    load_qa,
    load_sample_qa,
    record_quiz_attempt,
    save_qa,
    seed_default_qa_if_missing,
)
from quiz import check_answer, get_quiz_question, get_quiz_stats

try:
    import speech_recognition as sr
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False

load_dotenv()
seed_default_qa_if_missing()

st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Session Defaults ──────────────────────────────────────────────────────────
DEFAULTS = {
    "page": "Home",
    "api_key": "",
    "model_name": "openai/gpt-oss-20b",
    "student_name": "Student Explorer",
    "explain_style": "Simple & Friendly",
    "home_q": "",
    "clear_home_q": False,
    "ask_error": "",
    "last_answer": "",
    "last_question": "",
    "last_topic": "General",
    "last_saved_id": None,
    "feedback_vote": "",
    "copied_notice": False,
    "show_voice_dialog": False,
    "show_profile_dialog": False,
    "selected_qa_id": None,
    "quiz_used_ids": [],
    "quiz_results": [],
    "quiz_current": None,
    "quiz_answered": False,
    "quiz_active": False,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

if st.session_state.pop("clear_home_q", False):
    st.session_state.home_q = ""

# Map active page to sidebar button key
NAV_ITEMS = [
    ("Home", "nav_home", ":material/home:"),
    ("My Questions", "nav_questions", ":material/bookmark:"),
    ("Quiz Mode", "nav_quiz", ":material/sports_esports:"),
    ("Progress", "nav_progress", ":material/bar_chart:"),
    ("Settings", "nav_settings", ":material/settings:"),
]
active_nav_key = next((k for label, k, _ in NAV_ITEMS if label == st.session_state.page), "nav_home")

# ── Global & Exact Picture-Matched CSS ────────────────────────────────────────
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');

html, body, [data-testid="stAppViewContainer"], .main, button, input, textarea {{
  font-family: 'Nunito', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}}

/* Hide Streamlit top toolbar, menu, footer, and collapse controls */
#MainMenu, footer, [data-testid="stToolbar"], .stDeployButton,
[data-testid="collapsedControl"], [data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarHeader"] {{
  display: none !important;
}}
header[data-testid="stHeader"] {{
  background: transparent !important;
  height: 0 !important;
  min-height: 0 !important;
  pointer-events: none !important;
}}

/* Page Canvas */
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
.main {{
  background: #F4FAF6 !important;
}}
.block-container {{
  padding: 0.65rem 1.45rem 1.4rem 1.45rem !important;
  max-width: 100% !important;
}}

/* ── SIDEBAR ────────────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {{
  background: linear-gradient(180deg, #0D3D30 0%, #0A3227 100%) !important;
  min-width: 222px !important;
  max-width: 230px !important;
  transform: translateX(0) !important;
  visibility: visible !important;
  border-right: none !important;
  box-shadow: 4px 0 20px rgba(10, 42, 33, 0.14) !important;
}}
[data-testid="stSidebar"] > div:first-child {{
  padding-top: 0.4rem !important;
}}
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {{
  padding: 0.6rem 0.85rem 1rem 0.85rem !important;
}}

/* Sidebar Nav Buttons */
[data-testid="stSidebar"] [class*="st-key-nav_"] {{
  margin-bottom: 0.12rem !important;
}}
[data-testid="stSidebar"] [class*="st-key-nav_"] button {{
  width: 100% !important;
  justify-content: flex-start !important;
  gap: 0.65rem !important;
  background: transparent !important;
  border: none !important;
  border-radius: 13px !important;
  padding: 0.62rem 0.95rem !important;
  color: #EAF7EF !important;
  font-size: 0.96rem !important;
  font-weight: 700 !important;
  box-shadow: none !important;
  transition: background 0.18s ease, transform 0.12s ease !important;
}}
[data-testid="stSidebar"] [class*="st-key-nav_"] button:hover {{
  background: rgba(255, 255, 255, 0.12) !important;
}}
[data-testid="stSidebar"] [class*="st-key-nav_"] button p,
[data-testid="stSidebar"] [class*="st-key-nav_"] button span {{
  color: #EAF7EF !important;
  font-weight: 700 !important;
}}

/* Active Sidebar Pill */
[data-testid="stSidebar"] .st-key-{active_nav_key} button {{
  background: #9CE3BE !important;
  color: #0B2E22 !important;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.16) !important;
}}
[data-testid="stSidebar"] .st-key-{active_nav_key} button:hover {{
  background: #A9E9C8 !important;
}}
[data-testid="stSidebar"] .st-key-{active_nav_key} button p,
[data-testid="stSidebar"] .st-key-{active_nav_key} button span {{
  color: #0B2E22 !important;
  font-weight: 800 !important;
}}

/* ── TOP BAR AVATAR ────────────────────────────────────────────────────────── */
.st-key-top_bar_row {{
  margin-bottom: 0.15rem !important;
}}
.st-key-profile_btn button {{
  width: 38px !important;
  height: 38px !important;
  min-height: 38px !important;
  border-radius: 50% !important;
  padding: 0 !important;
  background: #CFEADA !important;
  border: 2px solid #86CFA9 !important;
  color: #0D4736 !important;
  box-shadow: 0 2px 8px rgba(15, 60, 45, 0.10) !important;
}}
.st-key-profile_btn button:hover {{
  background: #B9E2CB !important;
  transform: scale(1.04) !important;
}}
.st-key-profile_btn button span {{
  color: #0D4736 !important;
}}

/* ── HERO BANNER ───────────────────────────────────────────────────────────── */
.hero-wrap {{
  position: relative;
  overflow: hidden;
  border-radius: 22px;
  background: linear-gradient(135deg, #F3FBF6 0%, #E7F6ED 55%, #DCF1E5 100%);
  border: 1.5px solid #D1EBDC;
  padding: 0.85rem 1.8rem 0.45rem 1.9rem;
  margin-bottom: 0.85rem;
  box-shadow: 0 6px 22px rgba(15, 60, 45, 0.05);
}}
.hero-bg-waves {{
  position: absolute;
  left: 0;
  bottom: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}}
.hero-inner {{
  position: relative;
  z-index: 1;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}}
.hero-copy {{
  flex: 1.25;
  padding-bottom: 0.35rem;
}}
.hero-title {{
  font-size: 2.35rem;
  font-weight: 900;
  color: #122C24;
  line-height: 1.12;
  letter-spacing: -0.02em;
  margin-bottom: 0.45rem;
}}
.grow-word {{
  position: relative;
  display: inline-block;
  color: #1E8E5A;
}}
.grow-swoosh {{
  position: absolute;
  left: -4px;
  bottom: -6px;
  width: 106%;
  height: 14px;
  pointer-events: none;
}}
.hero-sub {{
  font-size: 0.98rem;
  font-weight: 700;
  color: #365449;
  line-height: 1.45;
  margin-bottom: 0.5rem;
}}
.hero-books {{
  margin-top: 0.15rem;
  line-height: 0;
}}
.hero-mascot {{
  flex: 0.9;
  display: flex;
  justify-content: center;
  align-items: flex-end;
  margin-bottom: -8px;
}}
.hero-tagline {{
  flex: 0.65;
  text-align: center;
  transform: rotate(-5deg);
  padding-right: 0.4rem;
}}
.tagline-top {{
  font-size: 1.45rem;
  font-weight: 900;
  color: #17493A;
  line-height: 1.15;
}}
.tagline-bot {{
  font-size: 1.55rem;
  font-weight: 900;
  color: #1E8E5A;
  line-height: 1.15;
}}

/* ── DASHBOARD CARDS ───────────────────────────────────────────────────────── */
.card-hdr {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.25rem;
}}
.card-title {{
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1.18rem;
  font-weight: 900;
  color: #142D25;
}}

/* 1. Ask a Topic Card */
.st-key-card_ask {{
  background: #FFF8DF !important;
  border: 1.5px solid #F3E5B1 !important;
  border-radius: 22px !important;
  padding: 1.15rem 1.35rem 1.2rem 1.35rem !important;
  box-shadow: 0 6px 20px rgba(15, 60, 45, 0.05) !important;
}}
.badge-instant {{
  display: inline-flex;
  align-items: center;
  gap: 4px;
  background: #FCECB4;
  border: 1px solid #F5D77F;
  color: #9A6600;
  border-radius: 999px;
  padding: 4px 12px;
  font-size: 0.78rem;
  font-weight: 800;
  white-space: nowrap;
}}

/* Unified Pill Input + Dark Green Circular Send Button */
.st-key-ask_input_row {{
  background: #FFFFFF !important;
  border: 1.5px solid #E8DFC0 !important;
  border-radius: 999px !important;
  padding: 4px 6px 4px 14px !important;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.04) !important;
  align-items: center !important;
  flex-wrap: nowrap !important;
}}
.st-key-home_q {{
  flex: 1 1 0% !important;
  min-width: 0 !important;
  width: auto !important;
}}
.st-key-home_q div[data-testid="stTextInputRootElement"],
.st-key-home_q div[data-testid="stTextInputRootElement"]:focus-within,
.st-key-home_q div[data-baseweb="input"],
.st-key-home_q div[data-baseweb="base-input"] {{
  border: none !important;
  border-width: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
  outline: none !important;
}}
.st-key-home_q [data-testid="InputInstructions"] {{
  display: none !important;
}}
.st-key-home_q input[data-testid="stTextInputField"],
.st-key-home_q input {{
  border: none !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
  outline: none !important;
  font-size: 0.96rem !important;
  font-weight: 600 !important;
  color: #163027 !important;
  padding: 0.45rem 0.25rem !important;
}}
.st-key-home_q input::placeholder {{
  color: #84928B !important;
}}
.st-key-send_btn {{
  flex: 0 0 auto !important;
  width: 44px !important;
}}
.st-key-send_btn button {{
  width: 44px !important;
  height: 44px !important;
  min-height: 44px !important;
  border-radius: 50% !important;
  background: #0D3E31 !important;
  border: none !important;
  color: #FFFFFF !important;
  padding: 0 !important;
  box-shadow: 0 3px 10px rgba(13, 62, 49, 0.28) !important;
}}
.st-key-send_btn button:hover {{
  background: #155947 !important;
  transform: scale(1.04) !important;
}}
.st-key-send_btn button span {{
  color: #FFFFFF !important;
}}

.or-divider {{
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: #6B7872;
  font-size: 0.85rem;
  font-weight: 700;
  margin: 0.15rem 0;
}}
.or-divider::before,
.or-divider::after {{
  content: "";
  flex: 1;
  border-top: 1px solid #E8DCB2;
}}

/* Mint Speak Instead Pill Button */
.st-key-speak_btn button {{
  background: #D9F2E4 !important;
  border: 1.5px solid #B5E0C7 !important;
  border-radius: 999px !important;
  color: #132F25 !important;
  font-size: 0.96rem !important;
  font-weight: 800 !important;
  padding: 0.56rem 1.2rem !important;
  box-shadow: 0 2px 8px rgba(30, 142, 90, 0.08) !important;
}}
.st-key-speak_btn button:hover {{
  background: #C6EBDA !important;
  border-color: #96D4B2 !important;
}}
.st-key-speak_btn button p,
.st-key-speak_btn button span {{
  color: #132F25 !important;
  font-weight: 800 !important;
}}

/* 2. My Saved Questions Card */
.st-key-card_saved {{
  background: #FFFFFF !important;
  border: 1.5px solid #E1EFE7 !important;
  border-radius: 22px !important;
  padding: 1.15rem 1.35rem 1.1rem 1.35rem !important;
  box-shadow: 0 6px 20px rgba(15, 60, 45, 0.05) !important;
}}
.st-key-va button,
.st-key-vd button {{
  background: transparent !important;
  border: none !important;
  color: #1E8E5A !important;
  font-size: 0.88rem !important;
  font-weight: 800 !important;
  padding: 0.1rem 0.25rem !important;
  min-height: 28px !important;
  box-shadow: none !important;
}}
.st-key-va button:hover,
.st-key-vd button:hover {{
  background: #EDF8F2 !important;
  border-radius: 8px !important;
}}
.st-key-va button p,
.st-key-vd button p {{
  color: #1E8E5A !important;
  font-weight: 800 !important;
}}

/* Saved Question Rows */
[class*="st-key-qrow_"] {{
  background: #F3F9F6 !important;
  border: 1px solid #E5F1EA !important;
  border-radius: 12px !important;
  padding: 1px 6px !important;
  align-items: center !important;
  margin-bottom: 0.12rem !important;
}}
[class*="st-key-qrow_"]:hover {{
  background: #EAF5EF !important;
  border-color: #CEE7D9 !important;
}}
[class*="st-key-qopen_"] {{
  flex: 1 1 auto !important;
}}
[class*="st-key-qopen_"] button {{
  width: 100% !important;
  justify-content: flex-start !important;
  background: transparent !important;
  border: none !important;
  color: #19322A !important;
  font-size: 0.9rem !important;
  font-weight: 700 !important;
  padding: 0.36rem 0.4rem !important;
  min-height: 34px !important;
  box-shadow: none !important;
  text-align: left !important;
}}
[class*="st-key-qopen_"] button p {{
  color: #19322A !important;
  font-weight: 700 !important;
  white-space: nowrap !important;
  overflow: hidden !important;
  text-overflow: ellipsis !important;
}}
[class*="st-key-qopen_"] button span[data-testid="stIconMaterial"] {{
  color: #1E8E5A !important;
}}
[class*="st-key-dh_"] {{
  flex: 0 0 auto !important;
  width: 34px !important;
}}
[class*="st-key-dh_"] button {{
  width: 32px !important;
  height: 32px !important;
  min-height: 32px !important;
  padding: 0 !important;
  background: transparent !important;
  border: none !important;
  border-radius: 8px !important;
  color: #5A6E65 !important;
  box-shadow: none !important;
}}
[class*="st-key-dh_"] button:hover {{
  background: #FDECEC !important;
  color: #C62828 !important;
}}

/* 3. Quiz Mode Card */
.st-key-card_quiz {{
  background: linear-gradient(145deg, #EFEAFF 0%, #DDD1FF 100%) !important;
  border: 1.5px solid #D1C2FA !important;
  border-radius: 22px !important;
  padding: 1.15rem 1.25rem !important;
  box-shadow: 0 6px 20px rgba(80, 45, 160, 0.08) !important;
}}
.st-key-home_quiz button {{
  background: #5E2BC4 !important;
  border: none !important;
  border-radius: 999px !important;
  color: #FFFFFF !important;
  font-size: 0.96rem !important;
  font-weight: 800 !important;
  padding: 0.56rem 1.2rem !important;
  box-shadow: 0 4px 12px rgba(94, 43, 196, 0.30) !important;
}}
.st-key-home_quiz button:hover {{
  background: #4C1FA8 !important;
  transform: translateY(-1px) !important;
}}
.st-key-home_quiz button p,
.st-key-home_quiz button span {{
  color: #FFFFFF !important;
  font-weight: 800 !important;
}}

/* 4. Your Progress Card */
.st-key-card_progress {{
  background: linear-gradient(180deg, #F3FBF7 0%, #FFFFFF 100%) !important;
  border: 1.5px solid #DCEEE4 !important;
  border-radius: 22px !important;
  padding: 1.15rem 1.25rem !important;
  box-shadow: 0 6px 20px rgba(15, 60, 45, 0.05) !important;
}}
.stat-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.5rem;
  text-align: center;
  margin: 0.45rem 0 0.7rem 0;
}}
.stat-val {{
  font-size: 1.45rem;
  font-weight: 900;
  color: #132C24;
  line-height: 1.15;
  margin-top: 0.2rem;
}}
.stat-lbl {{
  font-size: 0.74rem;
  font-weight: 700;
  color: #55675F;
  margin-top: 0.1rem;
}}
.xp-row {{
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-top: 0.3rem;
}}
.xp-track {{
  flex: 1;
  height: 11px;
  background: #DCEEE4;
  border-radius: 999px;
  overflow: hidden;
}}
.xp-fill {{
  height: 100%;
  background: linear-gradient(90deg, #1E9A64 0%, #27B477 100%);
  border-radius: 999px;
}}
.xp-text {{
  font-size: 0.88rem;
  font-weight: 900;
  color: #142D25;
  white-space: nowrap;
}}

/* 5. Voice Input Card */
.st-key-card_voice {{
  background: linear-gradient(160deg, #FFF3E3 0%, #FEEAD2 100%) !important;
  border: 1.5px solid #F6DCBA !important;
  border-radius: 22px !important;
  padding: 1.15rem 1.25rem !important;
  box-shadow: 0 6px 20px rgba(210, 110, 30, 0.07) !important;
}}
.st-key-mic_card button {{
  width: 62px !important;
  height: 62px !important;
  min-height: 62px !important;
  border-radius: 50% !important;
  background: linear-gradient(180deg, #F46B2A 0%, #DF4B10 100%) !important;
  border: 4px solid #FFE2C7 !important;
  color: #FFFFFF !important;
  padding: 0 !important;
  box-shadow: 0 0 0 6px rgba(234, 90, 26, 0.14), 0 6px 16px rgba(223, 75, 16, 0.30) !important;
}}
.st-key-mic_card button:hover {{
  transform: scale(1.06) !important;
  box-shadow: 0 0 0 9px rgba(234, 90, 26, 0.20), 0 8px 20px rgba(223, 75, 16, 0.36) !important;
}}
.st-key-mic_card button span {{
  color: #FFFFFF !important;
  font-size: 1.5rem !important;
}}

/* ── ANSWER BUBBLE & SUB-PAGE CARDS ────────────────────────────────────────── */
.ans-bubble {{
  background: #EFF9F3;
  border: 1.5px solid #C8E7D5;
  border-left: 5px solid #1E8E5A;
  border-radius: 16px;
  padding: 0.95rem 1.15rem;
  color: #142F26;
  font-size: 0.95rem;
  line-height: 1.65;
  margin-top: 0.55rem;
}}
.sub-card {{
  background: #FFFFFF;
  border: 1.5px solid #E1EFE7;
  border-radius: 20px;
  padding: 1.2rem 1.4rem;
  margin-bottom: 0.9rem;
  box-shadow: 0 4px 16px rgba(15, 60, 45, 0.05);
}}
.topic-chip {{
  display: inline-block;
  background: #E2F5EB;
  color: #145A3D;
  border-radius: 999px;
  padding: 2px 10px;
  font-size: 0.74rem;
  font-weight: 800;
}}
.st-key-ans_actions button {{
  background: #EFF8F3 !important;
  border: 1px solid #C9E7D6 !important;
  color: #17493A !important;
  border-radius: 12px !important;
  font-weight: 700 !important;
  font-size: 0.84rem !important;
}}
.st-key-ans_actions button:hover {{
  background: #DFF2E8 !important;
}}

/* Primary & Secondary Sub-page Buttons */
.stButton > button[kind="primary"] {{
  background: #1E8E5A !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 14px !important;
  font-weight: 800 !important;
}}
.stButton > button[kind="primary"]:hover {{
  background: #167348 !important;
}}
[class*="st-key-subcard_"] {{
  background: #FFFFFF !important;
  border: 1.5px solid #E1EFE7 !important;
  border-radius: 20px !important;
  padding: 1.2rem 1.4rem !important;
  margin-bottom: 0.9rem !important;
  box-shadow: 0 4px 16px rgba(15, 60, 45, 0.05) !important;
}}
</style>
""",
    unsafe_allow_html=True,
)


# ── AI & Voice Helpers ────────────────────────────────────────────────────────
def get_groq_key() -> str:
    return (st.session_state.api_key or os.getenv("GROQ_API_KEY") or "").strip()


def _pick_chat_models(client: Groq, preferred: str) -> list[str]:
    defaults = [preferred, "openai/gpt-oss-20b", "qwen/qwen3.8-27b", "openai/gpt-oss-120b"]
    seen = []
    for m in defaults:
        if m and m not in seen:
            seen.append(m)
    try:
        skip_tokens = ("whisper", "orpheus", "prompt-guard", "safeguard", "tts")
        for m in client.models.list().data:
            mid = getattr(m, "id", "")
            if mid and not any(tok in mid.lower() for tok in skip_tokens) and mid not in seen:
                seen.append(mid)
    except Exception:
        pass
    return seen


def ask_ai(question: str) -> str:
    key = get_groq_key()
    if not key or key == "your_groq_api_key_here":
        return "⚠️ AI service is not configured yet. Please set GROQ_API_KEY in .env."

    style_prompts = {
        "Simple & Friendly": "Explain concepts clearly in 3-5 simple sentences, include one memorable analogy, and end with a fitting emoji.",
        "Step-by-Step": "Break the explanation into 3-4 clear numbered steps using simple language, and end with a helpful emoji.",
        "Exam Ready": "Give a concise, accurate definition followed by 2 key exam points and one quick example, ending with an emoji.",
    }
    style_hint = style_prompts.get(st.session_state.explain_style, style_prompts["Simple & Friendly"])

    client = Groq(api_key=key)
    models_to_try = _pick_chat_models(client, st.session_state.model_name)
    last_err = ""
    for model_id in models_to_try:
        try:
            resp = client.chat.completions.create(
                model=model_id,
                messages=[
                    {
                        "role": "system",
                        "content": f"You are AI Study Buddy, a warm, encouraging tutor for students. {style_hint}",
                    },
                    {"role": "user", "content": question},
                ],
                temperature=0.7,
                max_tokens=450,
            )
            return resp.choices[0].message.content.strip()
        except Exception as exc:
            last_err = str(exc)
            if "401" in last_err or "403" in last_err:
                return "⚠️ Invalid API key in .env."
            if "429" in last_err:
                return "⚠️ Rate limit reached. Please wait a few seconds and try again."
            if "404" in last_err or "model_decommissioned" in last_err or "model_not_found" in last_err:
                continue
            break
    return f"⚠️ Could not get AI response: {last_err}"


def transcribe_audio_bytes(audio_bytes: bytes, filename: str = "voice.wav") -> tuple[str, str]:
    """Transcribe browser audio bytes via Groq Whisper, with SpeechRecognition fallback."""
    key = get_groq_key()
    if key and key != "your_groq_api_key_here":
        try:
            client = Groq(api_key=key)
            tx = client.audio.transcriptions.create(
                file=(filename, audio_bytes),
                model="whisper-large-v3-turbo",
                response_format="text",
            )
            text = tx.strip() if isinstance(tx, str) else getattr(tx, "text", "").strip()
            if text:
                return text, ""
        except Exception as exc:
            whisper_err = str(exc)
    else:
        whisper_err = ""

    if SR_AVAILABLE:
        try:
            recognizer = sr.Recognizer()
            with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
                audio_data = recognizer.record(source)
            return recognizer.recognize_google(audio_data).strip(), ""
        except Exception as exc:
            return "", f"Could not understand audio ({exc})."

    return "", whisper_err or "Voice transcription requires an active API key in .env."


def handle_ask_submission(question_text: str, clear_input: bool = True) -> None:
    clean_q = question_text.strip()
    if not clean_q:
        st.session_state.ask_error = "Please type or speak a question first."
        return

    st.session_state.ask_error = ""
    answer = ask_ai(clean_q)

    if answer.startswith("⚠️"):
        st.session_state.ask_error = answer
        return

    topic = detect_topic(clean_q)
    saved = save_qa(topic, clean_q, answer)
    st.session_state.last_question = clean_q
    st.session_state.last_answer = answer
    st.session_state.last_topic = topic
    st.session_state.last_saved_id = saved.get("id")
    st.session_state.feedback_vote = ""
    st.session_state.copied_notice = False
    if clear_input:
        st.session_state.clear_home_q = True


def on_enter_question() -> None:
    q = st.session_state.get("home_q", "").strip()
    if q and q != st.session_state.get("last_question", ""):
        handle_ask_submission(q, clear_input=True)


# ── Compute Live Stats ────────────────────────────────────────────────────────
entries = load_qa()
progress_data = load_progress()
q_asked = len(entries)
quiz_attempts = progress_data["quiz_attempts"]
quiz_correct = progress_data["quiz_correct"]
accuracy = round((quiz_correct / quiz_attempts) * 100) if quiz_attempts > 0 else 0
total_xp = q_asked * 10 + quiz_correct * 15
level = 1 + (total_xp // 100)
xp = total_xp % 100


# ── Dialogs (Modals) ──────────────────────────────────────────────────────────
@st.dialog("🎙️ Voice Input")
def voice_input_dialog():
    st.markdown(
        "<p style='color:#365449;font-weight:700;margin-bottom:0.4rem;'>"
        "Click the microphone below, ask your study question out loud, then click stop.</p>",
        unsafe_allow_html=True,
    )
    audio_file = st.audio_input("Record your question", label_visibility="collapsed")
    if audio_file is not None:
        audio_bytes = audio_file.getvalue()
        with st.spinner("Transcribing your voice…"):
            transcript, err = transcribe_audio_bytes(audio_bytes, getattr(audio_file, "name", "voice.wav"))
        if err:
            st.error(err)
        elif transcript:
            st.success(f"Heard: **{transcript}**")
            edited_q = st.text_input("Confirm or edit your question:", value=transcript, key="voice_confirm_q")
            if st.button("✨ Ask AI Study Buddy", type="primary", use_container_width=True):
                st.session_state.show_voice_dialog = False
                handle_ask_submission(edited_q, clear_input=True)
                st.rerun()
        else:
            st.warning("No speech detected. Try speaking closer to the mic.")

    if st.button("Close", use_container_width=True):
        st.session_state.show_voice_dialog = False
        st.rerun()


@st.dialog("📄 Saved Study Note")
def view_saved_qa_dialog(entry_id: int):
    item = next((e for e in load_qa() if e["id"] == entry_id), None)
    if not item:
        st.info("This question was deleted.")
        st.session_state.selected_qa_id = None
        return
    st.markdown(f"<span class='topic-chip'>{item['topic']}</span>", unsafe_allow_html=True)
    st.markdown(f"### {item['question']}")
    st.markdown(f"<div class='ans-bubble'>{item['answer']}</div>", unsafe_allow_html=True)
    st.caption(f"Saved on {item['timestamp']}")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗑️ Delete Question", use_container_width=True):
            delete_qa(entry_id)
            st.session_state.selected_qa_id = None
            st.rerun()
    with c2:
        if st.button("Close", type="primary", use_container_width=True):
            st.session_state.selected_qa_id = None
            st.rerun()


@st.dialog("🎓 Study Profile")
def profile_dialog():
    render_html(
        f"""
        <div class='sub-card' style='text-align:center;margin-bottom:0.6rem;'>
          <div style='font-size:1.3rem;font-weight:900;color:#142D25;'>{st.session_state.student_name}</div>
          <div style='color:#1E8E5A;font-weight:800;font-size:0.9rem;'>Level {level} • {total_xp} Total XP</div>
        </div>
        """
    )
    m1, m2, m3 = st.columns(3)
    m1.metric("Questions", q_asked)
    m2.metric("Quiz Accuracy", f"{accuracy}%")
    m3.metric("Level", level)
    if st.button("View Full Progress", type="primary", use_container_width=True):
        st.session_state.show_profile_dialog = False
        st.session_state.page = "Progress"
        st.rerun()
    if st.button("Close", use_container_width=True):
        st.session_state.show_profile_dialog = False
        st.rerun()


# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    render_html(
        f"""
        <div style='text-align:center;padding:0.65rem 0.25rem 0.75rem 0.25rem;'>
          <div style='display:flex;justify-content:center;margin-bottom:0.3rem;'>{GRAD_CAP_LOGO_SVG}</div>
          <div style='color:#FFFFFF;font-size:1.6rem;font-weight:900;line-height:1.12;letter-spacing:-0.01em;'>
            AI Study<br>Buddy
          </div>
          <div style='color:#B7E4CC;font-size:0.76rem;font-weight:700;margin-top:0.35rem;'>
            Learn &bull; Practice &bull; Level Up
          </div>
        </div>
        """
    )

    for label, btn_key, icon_name in NAV_ITEMS:
        if st.button(label, key=btn_key, icon=icon_name, use_container_width=True):
            st.session_state.page = label
            st.rerun()

    render_html(
        f"""
        <div style='margin-top:0.9rem;padding:0.65rem 0.4rem 0.35rem 0.4rem;text-align:center;'>
          <div style='display:flex;justify-content:center;margin-bottom:0.2rem;'>{TROPHY_SVG}</div>
          <div style='color:#F7C948;font-size:1.05rem;font-weight:900;line-height:1.2;'>Keep Going!</div>
          <div style='color:#DCEFE4;font-size:0.78rem;font-weight:700;margin-top:0.1rem;'>You're doing great!</div>
        </div>
        """
    )


# ── TOP BAR (Always visible across pages) ─────────────────────────────────────
with st.container(key="top_bar_row", horizontal=True, horizontal_alignment="right", vertical_alignment="center", gap="small"):
    if st.button("", key="profile_btn", icon=":material/person:", help="Student Profile"):
        st.session_state.show_profile_dialog = True


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: HOME
# ═════════════════════════════════════════════════════════════════════════════
if st.session_state.page == "Home":

    # Hero Banner
    render_html(HERO_ILLUSTRATION_HTML)

    # ── MIDDLE ROW: Ask a Topic (Left) + My Saved Questions (Right) ───────────
    mid_left, mid_right = st.columns([1.14, 1.0], gap="medium")

    with mid_left:
        with st.container(key="card_ask"):
            render_html(
                f"""
                <div class='card-hdr'>
                  <span class='card-title'>{LIGHTBULB_SVG}<span>Ask a Topic</span></span>
                  <span class='badge-instant'>✨ Get Instant Help</span>
                </div>
                """
            )

            with st.container(key="ask_input_row", horizontal=True, wrap=False, vertical_alignment="center", gap="small"):
                question = st.text_input(
                    "Ask a Topic",
                    label_visibility="collapsed",
                    placeholder="e.g. What is Python?",
                    key="home_q",
                    on_change=on_enter_question,
                )
                send_clicked = st.button("", key="send_btn", icon=":material/send:", help="Ask AI")

            st.markdown("<div class='or-divider'>or</div>", unsafe_allow_html=True)

            speak_clicked = st.button(
                "Speak Instead",
                key="speak_btn",
                icon=":material/mic:",
                use_container_width=True,
            )

            if send_clicked:
                with st.spinner("Thinking…"):
                    handle_ask_submission(question, clear_input=True)
                st.rerun()

            if speak_clicked:
                st.session_state.show_voice_dialog = True

            if st.session_state.ask_error:
                st.error(st.session_state.ask_error)

            # Answer area when a question is asked
            if st.session_state.last_answer:
                render_html(
                    f"""
                    <div class='ans-bubble'>
                      <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem;'>
                        <strong style='color:#0D3E31;'>🤖 {st.session_state.last_question}</strong>
                        <span class='topic-chip'>{st.session_state.last_topic}</span>
                      </div>
                      <div>{st.session_state.last_answer}</div>
                    </div>
                    """
                )
                with st.container(key="ans_actions", horizontal=True, gap="small"):
                    if st.button("Saved ✓" if st.session_state.last_saved_id else "Save", key="act_save", icon=":material/bookmark:"):
                        saved = save_qa(st.session_state.last_topic, st.session_state.last_question, st.session_state.last_answer)
                        st.session_state.last_saved_id = saved.get("id")
                        st.toast("Saved to My Questions!")
                    if st.button("Copy", key="act_copy", icon=":material/content_copy:"):
                        st.session_state.copied_notice = True
                        st.toast("Copied answer to clipboard!")
                    if st.button("Helpful", key="act_like", icon=":material/thumb_up:"):
                        st.session_state.feedback_vote = "up"
                        st.toast("Glad that helped! 👍")
                    if st.button("Clear", key="act_clear", icon=":material/close:"):
                        st.session_state.last_answer = ""
                        st.session_state.last_question = ""
                        st.session_state.copied_notice = False
                        st.rerun()

                if st.session_state.copied_notice:
                    safe_txt = json.dumps(st.session_state.last_answer)
                    st.html(
                        f"<script>navigator.clipboard && navigator.clipboard.writeText({safe_txt});</script>",
                        unsafe_allow_javascript=True,
                    )
                    st.session_state.copied_notice = False

    with mid_right:
        with st.container(key="card_saved"):
            hdr_l, hdr_r = st.columns([2.2, 1.0], vertical_alignment="center")
            with hdr_l:
                render_html(
                    f"<div class='card-title'>{BOOKMARK_SVG}<span>My Saved Questions</span></div>"
                )
            with hdr_r:
                with st.container(horizontal=True, horizontal_alignment="right"):
                    if st.button("View All →", key="va"):
                        st.session_state.page = "My Questions"
                        st.rerun()

            recent = list(reversed(entries[-4:])) if entries else []
            if not recent:
                render_html(
                    "<p style='color:#6B7C74;font-size:0.9rem;padding:1.4rem 0;text-align:center;font-weight:700;'>"
                    "No saved questions yet. Ask a topic to get started!</p>"
                )
            else:
                for entry in recent:
                    q_label = entry["question"]
                    if len(q_label) > 36:
                        q_label = q_label[:35] + "…"
                    with st.container(key=f"qrow_{entry['id']}", horizontal=True, vertical_alignment="center", gap="small"):
                        if st.button(q_label, key=f"qopen_{entry['id']}", icon=":material/description:", help=entry["question"]):
                            st.session_state.selected_qa_id = entry["id"]
                        if st.button("", key=f"dh_{entry['id']}", icon=":material/delete:", help="Delete question"):
                            delete_qa(entry["id"])
                            st.rerun()

    # ── BOTTOM ROW: Quiz Mode (Left) + Your Progress (Middle) + Voice Input (Right) ──
    bot_left, bot_mid, bot_right = st.columns([1.0, 1.42, 1.0], gap="medium")

    with bot_left:
        with st.container(key="card_quiz"):
            render_html(
                f"""
                <div style='display:flex;align-items:center;gap:0.55rem;margin-bottom:0.2rem;'>
                  {GAMEPAD_SVG}
                  <span style='font-size:1.2rem;font-weight:900;color:#1D1546;'>Quiz Mode</span>
                </div>
                <div style='font-size:0.86rem;font-weight:700;color:#544882;margin-bottom:0.75rem;'>
                  Test what you've learned!
                </div>
                """
            )
            ql, qr_col = st.columns([1.35, 1.0], vertical_alignment="center")
            with ql:
                if st.button("Start Quiz", key="home_quiz", icon=":material/play_arrow:", use_container_width=True):
                    st.session_state.quiz_used_ids = []
                    st.session_state.quiz_results = []
                    st.session_state.quiz_current = get_quiz_question([])
                    st.session_state.quiz_answered = False
                    st.session_state.quiz_active = True
                    st.session_state.page = "Quiz Mode"
                    st.rerun()
            with qr_col:
                render_html(
                    f"<div style='display:flex;justify-content:flex-end;margin-top:-10px;'>{CLIPBOARD_SVG}</div>"
                )

    with bot_mid:
        with st.container(key="card_progress"):
            pl, pr = st.columns([2.0, 1.15], vertical_alignment="center")
            with pl:
                render_html(
                    f"<div class='card-title'>{CHART_SVG}<span>Your Progress</span></div>"
                )
            with pr:
                with st.container(horizontal=True, horizontal_alignment="right"):
                    if st.button("View Details →", key="vd"):
                        st.session_state.page = "Progress"
                        st.rerun()

            render_html(
                f"""
                <div class='stat-grid'>
                  <div>
                    <div>{BUBBLE_ICON_SVG}</div>
                    <div class='stat-val'>{q_asked}</div>
                    <div class='stat-lbl'>Questions Asked</div>
                  </div>
                  <div>
                    <div>{TARGET_ICON_SVG}</div>
                    <div class='stat-val'>{accuracy}%</div>
                    <div class='stat-lbl'>Quiz Accuracy</div>
                  </div>
                  <div>
                    <div>{STAR_ICON_SVG}</div>
                    <div class='stat-val'>Level {level}</div>
                    <div class='stat-lbl'>Current Level</div>
                  </div>
                </div>
                <div class='xp-row'>
                  <div class='xp-track'>
                    <div class='xp-fill' style='width:{max(xp, 4)}%;'></div>
                  </div>
                  <div class='xp-text'>{xp} XP</div>
                </div>
                """
            )

    with bot_right:
        with st.container(key="card_voice"):
            render_html(
                f"""
                <div style='text-align:center;'>
                  <div style='display:inline-flex;align-items:center;gap:0.45rem;font-size:1.18rem;font-weight:900;color:#142D25;margin-bottom:0.25rem;'>
                    {MIC_HEADER_SVG}<span>Voice Input</span>
                  </div>
                  <div style='font-size:0.84rem;font-weight:700;color:#4F4840;line-height:1.35;margin-bottom:0.75rem;'>
                    Click to ask your question<br>using your voice.
                  </div>
                </div>
                """
            )
            with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center", gap="small"):
                render_html(f"<div style='line-height:0;'>{WAVEFORM_LEFT_SVG}</div>")
                if st.button("", key="mic_card", icon=":material/mic:", help="Ask using your voice"):
                    st.session_state.show_voice_dialog = True
                render_html(f"<div style='line-height:0;'>{WAVEFORM_RIGHT_SVG}</div>")


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: MY QUESTIONS
# ═════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "My Questions":
    st.markdown("## 📄 My Saved Questions")
    entries = load_qa()
    if not entries:
        st.markdown("<div class='sub-card'>No saved questions yet. Go to <b>Home</b> and ask something, or load sample study notes!</div>", unsafe_allow_html=True)
        if st.button("Load Sample Questions", type="primary"):
            load_sample_qa()
            st.rerun()
    else:
        f1, f2, f3 = st.columns([2, 1.2, 1], vertical_alignment="bottom")
        with f1:
            search_term = st.text_input("Search questions", placeholder="Search by keyword…")
        with f2:
            topics = ["All"] + sorted({e["topic"] for e in entries})
            selected_topic = st.selectbox("Filter by topic", topics)
        with f3:
            if st.button("🧹 Clear All", use_container_width=True):
                clear_all_qa()
                st.rerun()

        filtered = entries if selected_topic == "All" else [e for e in entries if e["topic"] == selected_topic]
        if search_term.strip():
            s = search_term.strip().lower()
            filtered = [e for e in filtered if s in e["question"].lower() or s in e["answer"].lower()]

        st.caption(f"Showing **{len(filtered)}** of **{len(entries)}** saved question(s)")

        for entry in reversed(filtered):
            with st.expander(f"📄 {entry['question']}  ·  [{entry['topic']}]"):
                st.markdown(f"<span class='topic-chip'>{entry['topic']}</span>", unsafe_allow_html=True)
                st.markdown(f"<div class='ans-bubble'>{entry['answer']}</div>", unsafe_allow_html=True)
                st.caption(f"Saved: {entry['timestamp']}")
                if st.button("🗑️ Delete", key=f"del_page_{entry['id']}"):
                    delete_qa(entry["id"])
                    st.rerun()


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: QUIZ MODE
# ═════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "Quiz Mode":
    st.markdown("## 🎮 Quiz Mode")
    entries = load_qa()
    if not entries:
        st.info("Save at least 1 question first on the Home page (or load sample questions in My Questions)!")
    else:
        ca, cb = st.columns(2)
        with ca:
            if st.button("▶️ Start New Quiz", type="primary", use_container_width=True):
                st.session_state.quiz_used_ids = []
                st.session_state.quiz_results = []
                st.session_state.quiz_current = get_quiz_question([])
                st.session_state.quiz_answered = False
                st.session_state.quiz_active = True
                st.rerun()
        with cb:
            if st.session_state.quiz_active:
                if st.button("⏹️ End Quiz", use_container_width=True):
                    st.session_state.quiz_active = False
                    st.rerun()

        if st.session_state.quiz_active:
            cur = st.session_state.quiz_current
            if cur is None:
                st.balloons()
                st.success("🎉 You completed all available quiz questions!")
                st.session_state.quiz_active = False
            else:
                total = len(entries)
                done = len(st.session_state.quiz_results)
                st.progress(done / total)
                st.caption(f"Question {done + 1} of {total}")
                render_html(
                    f"""
                    <div class='sub-card'>
                      <span class='topic-chip'>{cur['topic']}</span>
                      <h3 style='color:#142D25;margin:0.55rem 0 0 0;'>❓ {cur['question']}</h3>
                    </div>
                    """
                )
                user_ans = st.text_area("Your answer:", height=110, key=f"ans_{cur['id']}", placeholder="Explain in your own words…")
                if not st.session_state.quiz_answered:
                    if st.button("✅ Submit Answer", type="primary"):
                        if not user_ans.strip():
                            st.warning("Please write an answer first.")
                        else:
                            correct, score = check_answer(user_ans, cur["answer"])
                            st.session_state.quiz_results.append({
                                "question": cur["question"],
                                "correct": correct,
                                "score": score,
                                "user_answer": user_ans,
                                "correct_answer": cur["answer"],
                            })
                            record_quiz_attempt(cur["question"], correct, score, user_ans, cur["answer"])
                            st.session_state.quiz_used_ids.append(cur["id"])
                            st.session_state.quiz_answered = True
                            st.rerun()
                else:
                    last = st.session_state.quiz_results[-1]
                    if last["correct"]:
                        st.success(f"✅ Great job! Keyword match: {int(last['score'] * 100)}% (+15 XP)")
                    else:
                        st.error(f"❌ Not quite! Keyword match: {int(last['score'] * 100)}%")
                    st.markdown(f"<div class='ans-bubble'><b>Expected explanation:</b><br>{last['correct_answer']}</div>", unsafe_allow_html=True)
                    if st.button("➡️ Next Question", type="primary"):
                        st.session_state.quiz_current = get_quiz_question(st.session_state.quiz_used_ids)
                        st.session_state.quiz_answered = False
                        st.rerun()

        if not st.session_state.quiz_active and st.session_state.quiz_results:
            st.markdown("---")
            st.markdown("### 📊 Session Results")
            stats = get_quiz_stats(st.session_state.quiz_results)
            c1, c2, c3, c4 = st.columns(4)
            for col, val, lbl, clr in [
                (c1, stats["total"], "Total", "#142D25"),
                (c2, stats["correct"], "Correct ✅", "#1E8E5A"),
                (c3, stats["wrong"], "Wrong ❌", "#C62828"),
                (c4, f"{stats['percentage']}%", "Score", "#5E2BC4"),
            ]:
                col.markdown(
                    f"<div class='sub-card' style='text-align:center'><h2 style='color:{clr};margin:0'>{val}</h2><p style='margin:0;font-weight:700'>{lbl}</p></div>",
                    unsafe_allow_html=True,
                )
            for i, r in enumerate(st.session_state.quiz_results, 1):
                icon = "✅" if r["correct"] else "❌"
                with st.expander(f"{icon} Q{i}: {r['question']}"):
                    st.markdown(f"**Your answer:** {r['user_answer']}")
                    st.markdown(f"**Expected:** {r['correct_answer']}")
                    st.markdown(f"**Match:** {int(r['score'] * 100)}%")


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: PROGRESS
# ═════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "Progress":
    st.markdown("## 📊 Your Progress")
    c1, c2, c3, c4 = st.columns(4)
    for col, svg_ico, val, lbl in [
        (c1, BUBBLE_ICON_SVG, q_asked, "Questions Asked"),
        (c2, TARGET_ICON_SVG, f"{accuracy}%", "Quiz Accuracy"),
        (c3, STAR_ICON_SVG, f"Level {level}", "Current Level"),
        (c4, TROPHY_SVG, f"{total_xp} XP", "Total Experience"),
    ]:
        col.markdown(
            _compact(
                f"<div class='sub-card' style='text-align:center'>"
                f"<div style='height:38px;display:flex;align-items:center;justify-content:center'>{svg_ico}</div>"
                f"<h2 style='color:#142D25;margin:0.35rem 0 0 0'>{val}</h2>"
                f"<p style='color:#55675F;margin:0;font-weight:700'>{lbl}</p></div>"
            ),
            unsafe_allow_html=True,
        )

    render_html(
        f"""
        <div class='sub-card'>
          <h3 style='margin-top:0;color:#142D25;'>🏆 Level {level} Progress</h3>
          <div class='xp-row'>
            <div class='xp-track'><div class='xp-fill' style='width:{max(xp, 3)}%;'></div></div>
            <div class='xp-text'>{xp} / 100 XP</div>
          </div>
          <p style='color:#55675F;font-weight:700;margin:0.5rem 0 0 0;'>
            {100 - xp} XP needed to reach Level {level + 1} (Ask a question: +10 XP · Quiz correct: +15 XP)
          </p>
        </div>
        """
    )

    # Topic breakdown
    if entries:
        counts = {}
        for e in entries:
            t = e.get("topic", "General")
            counts[t] = counts.get(t, 0) + 1
        with st.container(key="subcard_topics"):
            st.markdown("<h3 style='margin-top:0;color:#142D25;'>📚 Topics Studied</h3>", unsafe_allow_html=True)
            for topic_name, cnt in sorted(counts.items(), key=lambda x: -x[1]):
                st.markdown(f"- **{topic_name}**: {cnt} question(s)")

    recent_quiz = progress_data.get("recent_quiz", [])
    if recent_quiz:
        with st.container(key="subcard_recent_quiz"):
            st.markdown("<h3 style='margin-top:0;color:#142D25;'>🎮 Recent Quiz Attempts</h3>", unsafe_allow_html=True)
            for r in reversed(recent_quiz[-6:]):
                icon = "✅" if r["correct"] else "❌"
                st.markdown(f"{icon} **{r['question']}** — {int(r['score'] * 100)}% ({r.get('timestamp', '')})")


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: SETTINGS
# ═════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == "Settings":
    st.markdown("## ⚙️ Settings")

    with st.container(key="subcard_prefs"):
        st.markdown("<h3 style='margin-top:0;color:#142D25;'>🎨 Study Preferences</h3>", unsafe_allow_html=True)
        name_val = st.text_input("Your Display Name", value=st.session_state.student_name, placeholder="e.g. Student Explorer")
        styles = ["Simple & Friendly", "Step-by-Step", "Exam Ready"]
        style_idx = styles.index(st.session_state.explain_style) if st.session_state.explain_style in styles else 0
        style_val = st.selectbox("Explanation Style", styles, index=style_idx)
        if st.button("💾 Save Preferences", type="primary"):
            st.session_state.student_name = name_val.strip() or "Student Explorer"
            st.session_state.explain_style = style_val
            st.success("✅ Preferences saved!")

    with st.container(key="subcard_voice"):
        st.markdown("<h3 style='margin-top:0;color:#142D25;'>🎙️ Voice Input</h3>", unsafe_allow_html=True)
        st.success("✅ Browser microphone voice input is ready to use.")

    with st.container(key="subcard_data"):
        st.markdown("<h3 style='margin-top:0;color:#142D25;'>🗄️ Study Data Management</h3>", unsafe_allow_html=True)
        d1, d2, d3 = st.columns(3)
        with d1:
            if st.button("📥 Load Sample Questions", use_container_width=True):
                added = load_sample_qa()
                st.success(f"Added {added} sample question(s)!")
                st.rerun()
        with d2:
            if st.button("🧹 Clear All Questions", use_container_width=True):
                clear_all_qa()
                st.success("All saved questions cleared!")
                st.rerun()
        with d3:
            if st.button("🔄 Reset Quiz Stats", use_container_width=True):
                clear_progress()
                st.session_state.quiz_results = []
                st.success("Quiz stats reset!")
                st.rerun()


# ── Open Active Modals ────────────────────────────────────────────────────────
if st.session_state.show_voice_dialog:
    voice_input_dialog()
elif st.session_state.selected_qa_id is not None:
    view_saved_qa_dialog(st.session_state.selected_qa_id)
elif st.session_state.show_profile_dialog:
    profile_dialog()
