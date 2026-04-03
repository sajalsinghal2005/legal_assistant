import streamlit as st
import google.generativeai as genai
import os
import json
import time
from PIL import Image
from dotenv import load_dotenv

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="LegalEase AI - Neon Pro",
    page_icon="??",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# GLOBAL STYLES + GLASSMORPHISM + ANIMATIONS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');

:root {
  --primary: #1e3a8a;
  --secondary: #7c3aed;
  --neon: #00e5ff;
  --text: #e2e8f0;
}

[data-testid='stAppViewContainer'] {
  background: linear-gradient(135deg, #1e3a8a 0%, #7c3aed 100%) !important;
  background-size: 200% 200% !important;
  animation: gradientShift 20s ease infinite !important;
  color: var(--text) !important;
  font-family: 'Inter', sans-serif !important;
}

@keyframes gradientShift {
  0% { background-position: 0% 0%; }
  50% { background-position: 100% 100%; }
  100% { background-position: 0% 0%; }
}

[data-testid='stHeader'], header, .css-14xtw13, .css-1e5imcs, .css-1qy61u4 {
  background: transparent !important;
  border: none !important;
}

footer {
  visibility: hidden;
}

.stApp {
  padding: 1.2rem !important;
}

.glass-card {
  background: rgba(17, 24, 39, 0.45);
  border: 1px solid rgba(255, 255, 255, 0.18);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  border-radius: 20px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
  transition: transform 0.3s ease, box-shadow 0.3s ease, border 0.3s ease;
}

.glass-card:hover {
  transform: translateY(-4px) scale(1.01);
  box-shadow: 0 24px 65px rgba(124, 58, 237, 0.45);
  border: 1px solid rgba(124, 58, 237, 0.5);
}

.hero-title {
  font-family: 'Poppins', sans-serif;
  font-weight: 800;
  font-size: clamp(2.5rem, 5vw, 5rem);
  text-align: center;
  color: #fff;
  letter-spacing: 0.03em;
  text-shadow: 0 0 18px rgba(124, 58, 237, 0.75), 0 0 26px rgba(0, 210, 255, 0.5);
  margin-bottom: 0.2rem;
}

.hero-subtitle {
  text-align: center;
  font-size: 1.35rem;
  color: #c4d7f0;
  filter: drop-shadow(0 0 10px rgba(124, 58, 237, 0.45));
  margin-bottom: 1.5rem;
}

.upload-card {
  border: 2px dashed rgba(156, 163, 175, 0.8);
  border-radius: 20px;
  background: rgba(15, 23, 42, 0.5);
  color: #e2e8f0;
  padding: 1.75rem;
  transition: border 0.3s ease, box-shadow 0.3s ease, transform 0.3s ease;
}

.upload-card:hover {
  border-color: rgba(124, 58, 237, 0.95);
  box-shadow: 0 0 25px rgba(124, 58, 237, 0.6);
  transform: scale(1.01);
}

.upload-card .icon {
  font-size: 2.2rem;
}

.button-primary > button {
  width: 100%;
  border-radius: 999px;
  padding: 0.95rem 1.2rem;
  font-size: 1.15rem;
  font-weight: 700;
  background: linear-gradient(90deg, #4f46e5 0%, #9333ea 100%) !important;
  color: #fff !important;
  border: none !important;
  box-shadow: 0 0 18px rgba(79, 70, 229, 0.45);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.button-primary > button:hover {
  transform: scale(1.04);
  box-shadow: 0 0 30px rgba(124, 58, 237, 0.75);
}

.card-title {
  font-size: 1.3rem;
  font-weight: 700;
  color: #dbeafe;
  margin-bottom: 0.8rem;
}

.risk-badge {
  display: inline-block;
  font-weight: 800;
  border-radius: 999px;
  padding: 0.45rem 1rem;
  color: #fff;
  text-transform: uppercase;
  box-shadow: 0 0 14px rgba(0,0,0,0.25);
}

.risk-low { background: linear-gradient(135deg, #10b981, #34d399); box-shadow: 0 0 16px #34d399; }
.risk-medium { background: linear-gradient(135deg, #f59e0b, #fb923c); box-shadow: 0 0 16px #fb923c; }
.risk-high { background: linear-gradient(135deg, #ef4444, #f87171); box-shadow: 0 0 16px #f87171; }

.rights-obligations {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.small-card {
  background: rgba(15, 23, 42, 0.6);
  border: 1px solid rgba(148, 163, 184, 0.2);
  border-radius: 16px;
  padding: 1rem;
  transition: transform 0.2s ease, border-color 0.2s ease;
}

.small-card:hover { border-color: rgba(99, 102, 241, 0.8); transform: translateY(-2px); }

.law-chip {
  border: 1px solid rgba(99, 102, 241, 0.45);
  background: rgba(15, 23, 42, 0.55);
  border-radius: 14px;
  padding: 0.9rem;
  margin-bottom: 0.7rem;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.law-chip:hover { transform: translateX(4px); box-shadow: 0 0 18px rgba(124, 58, 237, 0.45); border-color: rgba(124, 58, 237, 0.9); }

.checklist-item {
  display: flex;
  align-items: flex-start;
  gap: 0.8rem;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(148, 163, 184,0.2);
  border-radius: 14px;
  padding: 0.85rem 0.9rem;
  margin-bottom: 0.65rem;
}

.loading-dot {
  font-size: 1.1rem;
  animation: pulse 1.2s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 0.35; transform: translateY(0px); }
  50% { opacity: 1; transform: translateY(-2px); }
}

</style>
""", unsafe_allow_html=True)

# AI logic functions

def run_ai_analysis(file_data, mime_type):
    if not api_key:
        return None, "API Key Missing"
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = """
        Analyze this Indian legal document. Output valid JSON:
        {
          "document_type": "FIR or Legal Notice",
          "summary": "Fast readable summary in Hinglish.",
          "rights": ["Point 1", "Point 2"],
          "obligations": ["Point 1", "Point 2"],
          "laws": [{"section": "Section Name", "explanation": "Simple meaning"}],
          "next_steps": ["Step 1", "Step 2"],
          "risk_level": "Low/Medium/High"
        }
        Respond ONLY with raw JSON.
        """
        response = model.generate_content([{"mime_type": mime_type, "data": file_data}, prompt])
        text = response.text.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
        return json.loads(text), None
    except Exception as e:
        return None, str(e)


def load_v6_demo(is_fir=True):
    if is_fir:
        return {
            "document_type": "First Information Report (FIR)",
            "summary": "This is a digital record of an incident filed with the authorities. Investigation is currently active.",
            "rights": ["Right to access a copy", "Right to legal defense", "Right to transparency"],
            "obligations": ["Honest testimony required", "Evidence preservation", "Court appearance"],
            "laws": [{"section": "CrPC 154", "explanation": "Legal requirement for recording crime info."}],
            "next_steps": ["1. Secure case file", "2. Legal consultation", "3. Statement verification"],
            "risk_level": "High"
        }
    return {
        "document_type": "Legal Notice",
        "summary": "A formal warning issued prior to litigation. Response is critical within the deadline.",
        "rights": ["Contest every allegation", "Mediation option", "Counter-notice right"],
        "obligations": ["Strict 15-day deadline", "Acknowledge receipt"],
        "laws": [{"section": "CPC Section 80", "explanation": "Notice requirements for civil actions."}],
        "next_steps": ["1. Reply via advocate", "2. Evidence collation", "3. Settlement review"],
        "risk_level": "Medium"
    }

# Keep analysis state persistent
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None

# Top hero section
st.markdown('<div class="hero-title">?? LegalEase AI</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Understand legal documents in seconds</div>', unsafe_allow_html=True)

# top-level action bar
action_col1, action_col2, action_col3 = st.columns([2, 1, 1], gap='large')

with action_col1:
    st.markdown('<div class="glass-card" style="padding: 1.45rem;">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">?? Upload Document</div>', unsafe_allow_html=True)
    st.markdown('<div class="upload-card">', unsafe_allow_html=True)
    st.markdown('<div class="icon">??</div>', unsafe_allow_html=True)
    up_file = st.file_uploader('', type=['pdf', 'png', 'jpg', 'jpeg'], label_visibility='collapsed')

    if up_file:
        st.write(f"**{up_file.name}** selected")
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button('Analyze Document', key='analyze', help='Click to analyze uploaded document'):
        if up_file:
            with st.spinner('?? Analyzing legal document ...'):
                data, error = run_ai_analysis(up_file.read(), up_file.type)
                if error or not data:
                    st.warning('Analysis API failed, loading demo example.')
                    data = load_v6_demo(is_fir='fir' in up_file.name.lower())
                st.session_state.analysis_result = data
        else:
            st.warning('Please upload a document first.')

    st.markdown('</div>', unsafe_allow_html=True)

with action_col2:
    if st.button('Try Demo Case', key='demo'):
        st.session_state.analysis_result = load_v6_demo(is_fir=True)

with action_col3:
    if st.button('Analyze Another Document', key='reset'):
        st.session_state.analysis_result = None
        st.experimental_rerun()

# Output section
if st.session_state.analysis_result:
    data = st.session_state.analysis_result
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="card-title">?? Simplified Summary</div>', unsafe_allow_html=True)
    st.markdown(f'<p style="font-size:1.18rem; line-height:1.75; color:#e2e8f0;">{data["summary"]}</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Risk badge
    risk_class = 'risk-low' if data.get('risk_level','').lower() == 'low' else 'risk-medium' if data.get('risk_level','').lower() == 'medium' else 'risk-high'
    st.markdown('<div class="glass-card" style="padding:1rem 1.5rem; display:inline-block;">', unsafe_allow_html=True)
    st.markdown(f'<span class="risk-badge {risk_class}">{data.get("risk_level","Unknown")} risk</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # 2-col rights/obligations
    col1, col2 = st.columns(2, gap='large')
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">? Rights</div>', unsafe_allow_html=True)
        for item in data.get('rights', []):
            st.markdown(f'<p style="margin:0.35rem 0; color:#cbd5e1;">? {item}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">? Obligations</div>', unsafe_allow_html=True)
        for item in data.get('obligations', []):
            st.markdown(f'<p style="margin:0.35rem 0; color:#cbd5e1;">? {item}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Applicable laws
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">?? Applicable Laws</div>', unsafe_allow_html=True)
    for law in data.get('laws', []):
        st.markdown(f"<div class='law-chip'><strong>{law.get('section', 'Unknown')}</strong><br><span style='color:#cbd5e1;'>{law.get('explanation','-')}</span></div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Next Steps Checklist
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">?? Next Steps</div>', unsafe_allow_html=True)
    for step in data.get('next_steps', []):
        st.markdown(f"<div class='checklist-item'><span style='font-size:1.15rem;'>??</span><span style='color:#e2e8f0;'>{step}</span></div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown('<div class="glass-card" style="text-align:center; padding:2rem;">', unsafe_allow_html=True)
    st.markdown('<div class="card-title" style="font-size:1.6rem;">No Analysis Yet</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#94a3b8;">Upload a document or click Try Demo Case to instantly generate your legal dashboard.</p>', unsafe_allow_html=True)
    st.markdown('<div class="loading-dot">?</div> <div class="loading-dot" style="animation-delay: 0.2s;">?</div> <div class="loading-dot" style="animation-delay: 0.4s;">?</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div style="text-align:center; margin-top:1.5rem; color:#94a3b8;">LegalEase AI • Premium SaaS Dashboard • MNIT Hackathon</div>', unsafe_allow_html=True)
