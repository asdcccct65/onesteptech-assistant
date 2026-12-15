"""One Step Tech Assistant - v3 (redesign)
Run:  py -m pip install streamlit anthropic
      py -m streamlit run app.py
Optional AI: set ANTHROPIC_API_KEY for smarter answers."""
import json, os, html
import streamlit as st
import streamlit.components.v1 as components
from scam_rules import check, ADVICE

st.set_page_config(page_title="One Step Tech Assistant", page_icon="🛟", layout="centered")
GUIDES = json.load(open("guides.json", encoding="utf-8"))
BY_ID = {g["id"]: g for g in GUIDES}
SCAM_VIDEO = BY_ID["scam-text"]["video"]
API_KEY = os.getenv("ANTHROPIC_API_KEY")
ICONS = {"phone-settings": "⚙️", "forgot-passcode": "🔢", "google-recovery": "📧",
         "two-step": "🛡️", "locked-out": "🔐", "slow-phone": "🐢", "scam-text": "🚨", "chatgpt": "🤖"}
SHORT = {"phone-settings": "Phone settings to change", "forgot-passcode": "Forgot my passcode",
         "google-recovery": "Signed out of Google", "two-step": "Set up two-step security",
         "locked-out": "Locked out of an account", "slow-phone": "My phone is slow",
         "scam-text": "Is this text a scam?", "chatgpt": "How to use ChatGPT"}

st.markdown("""<style>
html {font-size: 21px !important;}
[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li,
[data-testid="stAlertContainer"] p, [data-testid="stWidgetLabel"] p,
.stTextInput input, .stTextArea textarea, .step, .help {font-size: 21px !important; line-height: 1.55;}
[data-testid="stMarkdownContainer"] h3 {font-size: 30px !important;}
[data-testid="stMarkdownContainer"] h4 {font-size: 25px !important;}
.stButton > button p {font-size: 21px !important; font-weight: 700;}
.stTabs [data-baseweb="tab"] p {font-size: 22px !important; font-weight: 700;}
.block-container {padding-top: 1.5rem; max-width: 820px;}
.hero {background: linear-gradient(135deg,#1F3A5F 0%,#2F5D8A 100%); color:#fff;
  border-radius: 22px; padding: 28px 30px; margin-bottom: 18px;}
.hero h1 {color:#fff; font-size: 42px !important; margin: 0 0 6px 0;}
.hero p {color:#E6EEF7; font-size: 22px !important; margin:0;}
.step {background:#fff; border-radius:16px; padding:16px 20px; margin:10px 0;
  border-left: 8px solid #E8772E; box-shadow: 0 2px 8px rgba(31,42,68,.08);}
.step b {color:#E8772E; font-size:22px;}
.gtitle {font-size: 30px !important; font-weight: 800; color:#1F3A5F; margin: 8px 0 4px 0;}
.stButton > button {width:100%; min-height: 78px; border-radius: 16px; font-size: 21px !important;
  font-weight: 700; background:#fff; color:#1F2A44; border: 2px solid #F1D9C2;
  box-shadow: 0 2px 8px rgba(31,42,68,.06);}
.stButton > button:hover {border-color:#E8772E; color:#E8772E;}
.stTabs [data-baseweb="tab"] {font-size: 22px !important; font-weight: 700; padding: 12px 18px;}
.help {background:#FFF1E3; border-radius:14px; padding:14px 18px; margin-top:14px;}
.stButton, .stButton > button {width:100% !important;}
.stButton > button {justify-content:flex-start; text-align:left; padding-left:22px;}
.hero h1 {font-size: clamp(30px, 8vw, 42px) !important; white-space: nowrap;}
[data-testid="stToolbar"], #MainMenu, [data-testid="stHeaderActionElements"], .stDeployButton {display:none !important;}
h1 a, h2 a, h3 a, h4 a {display:none !important;}
@media (max-width: 640px) {.hero {padding: 22px 20px;} .stTabs [data-baseweb="tab"] {padding: 10px 10px;}}
footer {visibility:hidden;}
</style>""", unsafe_allow_html=True)

def read_aloud(text, key):
    safe = json.dumps(text)
    components.html(f"""
    <div style="display:flex;gap:10px;font-family:sans-serif">
    <button style="font-size:21px;padding:12px 20px;border-radius:12px;border:none;background:#E8772E;color:#fff;cursor:pointer;font-weight:700"
      onclick='speechSynthesis.cancel(); var u=new SpeechSynthesisUtterance({safe}); u.rate=0.85; speechSynthesis.speak(u);'>
      🔊 Read it to me</button>
    <button style="font-size:21px;padding:12px 20px;border-radius:12px;border:2px solid #1F3A5F;background:#fff;color:#1F3A5F;cursor:pointer;font-weight:700"
      onclick='speechSynthesis.cancel();'>⏹ Stop</button></div>""", height=72)

def ask_ai(system, user):
    if not API_KEY:
        return None
    import anthropic
    client = anthropic.Anthropic(api_key=API_KEY)
    msg = client.messages.create(model="claude-haiku-4-5-20251001", max_tokens=600,
                                 system=system, messages=[{"role": "user", "content": user}])
    return msg.content[0].text

def show_guide(g, key=""):
    st.markdown(f'<div class="gtitle">{ICONS.get(g["id"],"📘")} {html.escape(g["title"])}</div>', unsafe_allow_html=True)
    read_aloud(g["title"] + ". " + " ".join(f"Step {i}. {s}" for i, s in enumerate(g["steps"], 1)), g["id"] + key)
    for i, s in enumerate(g["steps"], 1):
        st.markdown(f'<div class="step"><b>Step {i}</b><br>{html.escape(s)}</div>', unsafe_allow_html=True)
    st.markdown("#### ▶️ Watch me do it")
    if g["video"].startswith("http"):
        st.video(g["video"])
    st.markdown('<div class="help">💬 <b>Still stuck?</b> That\'s okay. Ask a family member to sit with you, '
                'or try these steps again slowly. Never give a code or password to someone who calls you.</div>',
                unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🛟 One Step Tech</h1>'
            '<p>Simple tech help, one step at a time. No jargon, no rush.</p></div>', unsafe_allow_html=True)

if "pick" not in st.session_state:
    st.session_state.pick = None

tab1, tab2, tab3 = st.tabs(["🏠 Problems", "💬 Ask", "🚨 Scam?"])

with tab1:
    if st.session_state.pick:
        if st.button("⬅️  Back to all problems", use_container_width=True):
            st.session_state.pick = None
            st.rerun()
        show_guide(BY_ID[st.session_state.pick], "p")
    else:
        st.markdown("### What can I help you with today?")
        cols = st.columns(2)
        for n, g in enumerate(GUIDES):
            with cols[n % 2]:
                if st.button(f'{ICONS.get(g["id"],"📘")}  {SHORT.get(g["id"], g["title"])}', key="b_" + g["id"], use_container_width=True):
                    st.session_state.pick = g["id"]
                    st.rerun()

with tab2:
    st.markdown("### Type your question in your own words")
    q = st.text_input("Your question", placeholder="Example: I forgot my Gmail password", label_visibility="collapsed")
    if q:
        ql = q.lower()
        match = max(GUIDES, key=lambda g: sum(k in ql for k in g["keywords"]))
        if sum(k in ql for k in match["keywords"]) > 0:
            show_guide(match, "q")
        else:
            ans = ask_ai("You help older adults with technology. Answer in short numbered steps, plain words, no jargon. If it could be a scam, warn them.", q)
            st.info(ans or "I don't have a guide for that yet. Try the 'Pick a problem' tab, or ask a family member.")

with tab3:
    st.markdown("### Paste the message, email, or describe the pop-up")
    msg = st.text_area("Message", height=160, label_visibility="collapsed",
                       placeholder="Example: Your package is on hold. Pay $1.99 at this link...")
    if st.button("🔍  Check it for me", use_container_width=True) and msg:
        level, hits = check(msg)
        (st.error if "HIGH" in level else st.warning if "CAUTION" in level else st.success)(level)
        for h in hits:
            st.markdown(f"🚩 {h}")
        ai = ask_ai("You are a scam-safety helper for older adults. In 3 short sentences, say if this looks like a scam and why, in plain words.", msg)
        if ai:
            st.info(ai)
        st.markdown("#### What to do")
        for a in ADVICE:
            st.markdown(f'<div class="step">{html.escape(a)}</div>', unsafe_allow_html=True)
        read_aloud(level + ". " + ". ".join(hits) + ". What to do: " + " ".join(ADVICE), "scam")
        st.markdown("#### ▶️ Watch: How To Spot A Scam Text")
        st.video(SCAM_VIDEO)

st.markdown("<br><center style='color:#6B7280;font-size:17px'>Made by One Step Tech · youtube.com/@OneStepTech-b1u</center>", unsafe_allow_html=True)
