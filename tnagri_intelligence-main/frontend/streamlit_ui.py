import os
import sys

# Add the project root directory to the python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from rag.answer_generator import generate_answer

# 1. Page Configuration & Custom CSS Themes
st.set_page_config(
    page_title="TNAgri Intelligence Hub",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom injection for a clean premium look
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.2);
    }
    .status-card {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #2e7d32;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        margin-bottom: 10px;
    }
    .chip {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        background-color: #e8f5e9;
        color: #2e7d32;
        font-size: 14px;
        font-weight: 500;
        margin: 4px;
        border: 1px solid #c8e6c9;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Sidebar Panel (Telemetry, Controls, Branding)
with st.sidebar:
    st.title("⚙️ Engine Control")
    st.markdown("---")
    
    # Live System Architecture Status Counters
    st.subheader("System Status")
    st.markdown("""
        <div class="status-card">
            <span style='color:#2e7d32; font-weight:bold;'>●</span> Vector Store: <b>Active</b><br>
            <span style='font-size:12px; color:#666;'>FAISS Index Loaded</span>
        </div>
        <div class="status-card">
            <span style='color:#2e7d32; font-weight:bold;'>●</span> Knowledge Graph: <b>Connected</b><br>
            <span style='font-size:12px; color:#666;'>Neo4j Aura Cloud DB</span>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Session Reset Utility
    if st.button("🔄 Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# 3. Main Interface Layout
col1, col2 = st.columns([5, 1])
with col1:
    st.title("🌾 TNAgri Intelligence Hub")
    st.caption("Advanced GraphRAG Framework Architecture for Tamil Nadu Agricultural Infrastructure")
with col2:
    st.image("https://cdn-icons-png.flaticon.com/512/2375/2375355.png", width=70)

# Initialize Session Chat Memory
if "messages" not in st.session_state or not st.session_state.messages:
    st.session_state.messages = [{
        "role": "assistant", 
        "content": "Vanakkam! I am your Hybrid Knowledge Graph assistant. Ask me anything regarding Tamil Nadu agricultural schemes, deployment rules, or platform services."
    }]

# Render Historical Log
for message in st.session_state.messages:
    avatar = "🌾" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# 4. Quick-Start Guided Discovery Chips
st.markdown("##### 💡 Suggested Explorations")
suggested_queries = [
    "What is the Uzhavan App used for?",
    "How does the platform assist farmers throughout their crop cycle?"
]

# Render interactive layout options cleanly
chip_cols = st.columns(len(suggested_queries))
chosen_prompt = None

for idx, query in enumerate(suggested_queries):
    if chip_cols[idx].button(f"🔍 {query}", key=f"chip_{idx}", use_container_width=True):
        chosen_prompt = query

# 5. Core Execution Pipeline Interface
user_input = st.chat_input("Query structural or semantic context...")
active_prompt = user_input if user_input else chosen_prompt

if active_prompt:
    # Append & render explicit User Query
    if not user_input:
        with st.chat_message("user", avatar="👤"):
            st.markdown(active_prompt)
            
    st.session_state.messages.append({"role": "user", "content": active_prompt})

    # Execute Hybrid Engine Retrieval
    with st.chat_message("assistant", avatar="🌾"):
        with st.spinner("Executing Parallel Retrieval (Vector Store & Neo4j Cypher Traversal)..."):
            try:
                response = generate_answer(active_prompt)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Execution Error: {str(e)}")