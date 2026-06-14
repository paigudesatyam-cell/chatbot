import os
import time
import json
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components
from src.chatbot import FAQChatbot

# Page configuration and titles
st.set_page_config(page_title="Advanced FAQ Engine", page_icon="🤖", layout="centered")

# --- PERFECT UI FIX: HIDE DEPLOY BUTTON ONLY (KEEPING 3 DOTS) ---
st.markdown("""
    <style>
        /* Target and hide the Deploy button link inside the header */
        .stAppHeader a {
            display: none !important;
        }
        /* Ensure the toolbar actions and 3 dots remain untouched and visible */
        [data-testid="stAppHeaderToobar"], [data-testid="stActionButton"] {
            display: inline-flex !important;
        }
        footer {
            visibility: hidden !important;
        }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 Intelligent FAQ Chatbot")
st.write("An enterprise-grade retrieval engine covering CS, Advanced AI, and Environmental Frameworks.")

# File paths
HISTORY_FILE = os.path.join('data', 'chat_history.json')

def get_default_greeting():
    return [{"role": "assistant", "content": "Hello! How can I assist with your engineering queries today?", "time": datetime.now().strftime("%I:%M %p")}]

# Load permanent log history for the sidebar viewer
def load_permanent_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if data:
                    return data
        except Exception:
            pass
    return get_default_greeting()

# Save/Append to the permanent file database
def save_permanent_history(messages):
    os.makedirs('data', exist_ok=True)
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(messages, f, indent=4)

# Load chatbot engine directly from disk
def load_chatbot():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    faqs_path = os.path.join(base_dir, 'data', 'faqs.json')
    return FAQChatbot(faqs_path)

bot = load_chatbot()

# --- SYSTEM ARCHITECTURE SIDEBAR ---
with st.sidebar:
    st.markdown("### 📊 **System Architecture Metrics**")
    st.markdown("""
    <div style="background-color: #0f172a; padding: 12px; border-radius: 8px; border: 1px solid #1e293b; margin-bottom: 20px;">
        <p style="color: #38bdf8; font-weight: bold; margin: 0 0 5px 0; font-size: 13px;">📊 Core Algorithm: <span style="color: #fff;">TF-IDF + Cosine</span></p>
        <p style="color: #38bdf8; font-weight: bold; margin: 0 0 5px 0; font-size: 13px;">🧠 Typo Fallback: <span style="color: #34d399;">Active (Levenshtein)</span></p>
        <p style="color: #38bdf8; font-weight: bold; margin: 0; font-size: 13px;">📝 Dynamic Learning: <span style="color: #a78bfa;">Active (File I/O)</span></p>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("🧠 **Admin: Knowledge Update Center**", expanded=False):
        st.markdown("<p style='color: #94a3b8; font-size: 12px;'>Teach the chatbot a new query instantly.</p>", unsafe_allow_html=True)
        new_q = st.text_input("New Question:", placeholder="e.g., Who developed this?")
        new_a = st.text_area("Correct Answer:", placeholder="e.g., Developed by Satyam...")
        
        if st.button("💾 Commit to Database", use_container_width=True):
            if new_q.strip() and new_a.strip():
                simulated_query = f"learn: {new_q.strip()} -> {new_a.strip()}"
                success_msg = bot.get_response(simulated_query)
                st.success("Knowledge Saved!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Fill out both fields.")

    st.markdown("### 💡 **What you can ask me:**")
    st.markdown("""
    <div style="background-color: #1e293b; padding: 15px; border-radius: 10px; border: 1px solid #334155; margin-bottom: 20px;">
        <ul style="color: #f8fafc; list-style-type: square; padding-left: 20px; line-height: 1.8; font-size: 13px; margin: 0;">
            <li>Greetings (Hi/Hello)</li>
            <li>Artificial Intelligence</li>
            <li>Machine Learning vs Deep Learning</li>
            <li>Algorithms & Optimization</li>
            <li>NLP Tools (NLTK/SpaCy)</li>
            <li>Cosine Similarity Math</li>
            <li>Climate Change Metrics</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # 📜 PERMANENT LOGS DISPLAY: Reads the file directly. Never gets wiped.
    with st.expander("📜 **View Stored Chat History Log**", expanded=False):
        st.markdown("<p style='color: #94a3b8; font-size: 11px;'>Permanent database records inside chat_history.json:</p>", unsafe_allow_html=True)
        history_logs = load_permanent_history()
        user_turns = [msg for msg in history_logs if msg["role"] == "user"]
        bot_turns = [msg for msg in history_logs if msg["role"] == "assistant"]
        
        if not user_turns:
            st.info("No past logs found.")
        else:
            for idx, u_msg in enumerate(user_turns):
                st.markdown(f"**💬 Query {idx+1}:** `{u_msg['content']}`")
                if idx < len(bot_turns):
                    st.markdown(f"**🤖 Bot:** *{bot_turns[idx]['content']}*")
                st.markdown("<hr style='margin: 8px 0; border: 0.5px solid #334155;'>", unsafe_allow_html=True)

    # 🧹 CLEAR BUTTON: Wipes active UI screen state only. Leaves the file database untouched.
    if st.button("🧹 Clear Conversation View", use_container_width=True):
        st.session_state.messages = get_default_greeting()
        st.toast("Active screen cleared! Log archive remains completely safe.")
        time.sleep(0.5)
        st.rerun()

# --- STATIC SECTION: QUICK SUGGESTIONS ---
st.markdown("<p style='color: #94a3b8; font-size: 13px; margin-top: 15px; margin-bottom: 5px;'>🚀 Quick test queries for evaluation:</p>", unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
suggested_query = None
with col1:
    if st.button("📈 ML vs DL?", use_container_width=True):
        suggested_query = "machine learning vs deep learning"
with col2:
    if st.button("🧠 What is AI?", use_container_width=True):
        suggested_query = "what is artificial intelligence"
with col3:
    if st.button("🌍 Climate Change?", use_container_width=True):
        suggested_query = "what is climate change"

st.markdown("---") 

# FIXED: Main screen now ALWAYS loads a clean greeting on refresh instead of ancient history!
if "messages" not in st.session_state:
    st.session_state.messages = get_default_greeting()

# --- ACTIVE CHAT DISPLAY ---
for message in st.session_state.messages:
    if message["role"] == "user":
        left_space, right_msg = st.columns([1, 3])
        with right_msg:
            with st.chat_message("user"):
                st.write(message["content"])
                st.caption(f"✓ Sent • {message['time']}")
    else:
        left_msg, right_space = st.columns([3, 1])
        with left_msg:
            with st.chat_message("assistant"):
                st.write(message["content"])
                st.caption(f"🤖 Bot • {message['time']}")

# --- SCROLL ANCHOR LOCATION ---
st.markdown("<div id='chat-bottom-anchor' style='margin-bottom: 50px;'></div>", unsafe_allow_html=True)

# --- WHATSAPP-STYLE SCROLL BUTTON INTERACTIVE INJECTION ---
components.html(
    """
    <div id="wa-scroll-btn" style="
        position: fixed;
        bottom: 120px;
        right: 40px;
        background-color: #202c33;
        color: #aebac1;
        width: 44px;
        height: 44px;
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        box-shadow: 0px 3px 8px rgba(0,0,0,0.5);
        cursor: pointer;
        font-size: 20px;
        z-index: 9999999;
        font-family: Arial, sans-serif;
        user-select: none;
        opacity: 0;
        transition: opacity 0.3s ease;
        pointer-events: none;
    ">
        ↓
    </div>

    <script>
        var mainContainer = window.parent.document.querySelector('[data-testid="stMainBlockContainer"]') || window.parent.document.querySelector('.main');
        var btn = document.getElementById('wa-scroll-btn');
        
        window.parent.document.body.appendChild(btn);

        btn.addEventListener('click', function() {
            var anchor = window.parent.document.getElementById('chat-bottom-anchor');
            if(anchor) {
                anchor.scrollIntoView({behavior: 'smooth'});
            }
        });

        if(mainContainer) {
            window.parent.addEventListener('scroll', function() {
                var totalHeight = window.parent.document.documentElement.scrollHeight - window.parent.innerHeight;
                var currentScroll = window.parent.pageYOffset || window.parent.document.documentElement.scrollTop;
                
                if (totalHeight - currentScroll > 200) {
                    btn.style.opacity = "1";
                    btn.style.pointerEvents = "auto";
                } else {
                    btn.style.opacity = "0";
                    btn.style.pointerEvents = "none";
                }
            }, true);
        }
    </script>
    """,
    height=0,
)

# Handle standard chat entry pipelines
user_query = st.chat_input("Type your question here...")
if suggested_query:
    user_query = suggested_query

if user_query:
    current_time = datetime.now().strftime("%I:%M %p")
    st.session_state.messages.append({"role": "user", "content": user_query, "time": current_time})
    
    # Save directly to the file database log layout
    all_logs = load_permanent_history()
    all_logs.append({"role": "user", "content": user_query, "time": current_time})
    save_permanent_history(all_logs)
    st.rerun()
    
if st.session_state.messages[-1]["role"] == "user":
    current_time = datetime.now().strftime("%I:%M %p")
    last_user_query = st.session_state.messages[-1]["content"]
    
    with st.chat_message("assistant"):
        with st.spinner("Bot is typing..."):
            time.sleep(1.5)
            response = bot.get_response(last_user_query)
            
    st.session_state.messages.append({"role": "assistant", "content": response, "time": current_time})
    
    # Mirror response directly into file log database
    all_logs = load_permanent_history()
    all_logs.append({"role": "assistant", "content": response, "time": current_time})
    save_permanent_history(all_logs)
    st.rerun()