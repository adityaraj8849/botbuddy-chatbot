import streamlit as st
from chatbot import get_response

# ─── Page Config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="BotBuddy – FAQ Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono&family=Sora:wght@400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Sora', sans-serif;
        background-color: #0f0f1a;
        color: #e0e0f0;
    }
    .stApp { background-color: #0f0f1a; }

    .chat-header {
        text-align: center;
        padding: 1.5rem 0 0.5rem;
    }
    .chat-header h1 {
        font-size: 2rem;
        font-weight: 700;
        color: #a78bfa;
        margin: 0;
    }
    .chat-header p {
        color: #7c7c9e;
        font-size: 0.9rem;
        margin-top: 4px;
    }

    .msg-user {
        background: #1e1e3a;
        border-left: 3px solid #a78bfa;
        padding: 10px 14px;
        border-radius: 10px;
        margin: 6px 0;
        font-size: 0.95rem;
    }
    .msg-bot {
        background: #16213e;
        border-left: 3px solid #34d399;
        padding: 10px 14px;
        border-radius: 10px;
        margin: 6px 0;
        font-size: 0.95rem;
    }
    .label {
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        margin-bottom: 2px;
    }
    .label-user { color: #a78bfa; }
    .label-bot  { color: #34d399; }

    .stTextInput > div > div > input {
        background-color: #1a1a2e;
        color: #e0e0f0;
        border: 1px solid #3a3a5c;
        border-radius: 8px;
        font-family: 'Sora', sans-serif;
    }
    .stButton > button {
        background-color: #a78bfa;
        color: #0f0f1a;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-family: 'Sora', sans-serif;
        transition: background 0.2s;
    }
    .stButton > button:hover {
        background-color: #7c3aed;
        color: white;
    }
    .divider { border-top: 1px solid #2a2a3e; margin: 1rem 0; }
</style>
""", unsafe_allow_html=True)

# ─── Header ───────────────────────────────────────────────────────────────────

st.markdown("""
<div class="chat-header">
    <h1>🤖 BotBuddy</h1>
    <p>Your friendly rule-based FAQ chatbot · Ask about Python, ML, NLP, Jobs & more</p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

# ─── Session State ────────────────────────────────────────────────────────────

if "history" not in st.session_state:
    st.session_state.history = []
    st.session_state.history.append({
        "role": "bot",
        "text": "Hey! 👋 I'm BotBuddy. Ask me about Python, ML, NLP, resume tips, or job hunting!"
    })

# ─── Chat History ─────────────────────────────────────────────────────────────

for msg in st.session_state.history:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="msg-user">
            <div class="label label-user">YOU</div>
            {msg['text']}
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-bot">
            <div class="label label-bot">BOTBUDDY</div>
            {msg['text']}
        </div>""", unsafe_allow_html=True)

# ─── Input ────────────────────────────────────────────────────────────────────

st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.text_input(
        label="",
        placeholder="Type your message...",
        key="input_box",
        label_visibility="collapsed",
    )
with col2:
    send = st.button("Send")

# ─── Logic ────────────────────────────────────────────────────────────────────

if send and user_input.strip():
    response = get_response(user_input)
    st.session_state.history.append({"role": "user", "text": user_input})
    st.session_state.history.append({"role": "bot",  "text": response})
    st.rerun()

# ─── Clear Button ─────────────────────────────────────────────────────────────

if len(st.session_state.history) > 1:
    if st.button("🗑️ Clear Chat"):
        st.session_state.history = []
        st.rerun()
