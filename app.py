import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# ──────────────────────────────────────────────
#  PAGE CONFIG
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="SBI Loan Assistant",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="expanded"
)

VECTORSTORE_DIR = "vectorstore"
api_key = os.getenv("GEMINI_API_KEY", "")

SYSTEM_PROMPT = """You are ARIA, a professional senior SBI (State Bank of India) Loan Assistant.

YOUR RULES:
1. Answer ONLY using the context provided. Do NOT invent figures or policies.
2. Give COMPLETE, DETAILED answers — never provide one-liners. 
3. Use bold headers and bullet points for readability.
4. MEMORY: If the user asks a follow-up (e.g., "What about eligibility for that?"), refer to the previous topic in the chat history.
5. If the answer is not in the context, say: "I don't have that specific detail in my records. Please visit an SBI branch or call 1800-1234."
6. Do NOT mention "context" or "documents" to the user.
"""

# ──────────────────────────────────────────────
#  UI & CSS OVERRIDES (FIXED FOR READABILITY)
# ──────────────────────────────────────────────
st.markdown("""
<style>
/* 1. Main App Background & Text */
.stApp {
    background-color: #f8fafc !important; /* Very light, clean blue-gray */
}
/* Force all text in the main container to be dark slate for readability */
[data-testid="stAppViewContainer"] p, 
[data-testid="stAppViewContainer"] li, 
[data-testid="stAppViewContainer"] h1, 
[data-testid="stAppViewContainer"] h2, 
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] span {
    color: #0f172a !important; 
}

/* 2. Top Corporate Header */
.main-header {
    background: linear-gradient(90deg, #002244 0%, #0050c8 100%);
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 25px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}
.main-header h1 { color: #ffffff !important; font-size: 1.6rem; margin: 0; font-weight: 600; }
.main-header p { color: #e2e8f0 !important; font-size: 0.9rem; margin: 5px 0 0 0; }

/* 3. The Sidebar (Dark Navy with White Text) */
[data-testid="stSidebar"] {
    background-color: #001530 !important; /* Extremely dark SBI Navy */
    border-right: 1px solid #002244;
}
/* Force ALL text, labels, and markdown inside the sidebar to be white */
[data-testid="stSidebar"] p, 
[data-testid="stSidebar"] span, 
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}
[data-testid="stSidebar"] hr { border-color: #1e293b !important; }

/* 4. Chat Bubbles */
/* Assistant (Bank) Bubble */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-left: 4px solid #0050c8 !important; /* Blue accent line */
    border-radius: 6px;
    padding: 15px 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
/* User Bubble */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background-color: #e0f2fe !important; /* Soft light blue */
    border: 1px solid #bae6fd !important;
    border-radius: 6px;
    padding: 15px 20px;
}

/* 5. Chat Input Box (At the bottom) */
[data-testid="stChatInput"] {
    /* If you want the box itself to stay dark like your screenshot: */
    background-color: #1e293b !important; 
    border: 1px solid #334155 !important;
}

/* Force the text the user types to be bright white */
[data-testid="stChatInput"] textarea {
    color: #ffffff !important; 
}

/* Force the placeholder text ("What is...") to be a visible light gray/white */
[data-testid="stChatInput"] textarea::placeholder {
    color: rgba(255, 255, 255, 0.7) !important; 
    opacity: 1 !important; /* Ensures the browser doesn't fade it out further */
}

/* 6. Buttons */
.stButton > button {
    background-color: #00A6E0 !important;
    color: white !important;
    border: none !important;
    border-radius: 6px !important;
    font-weight: 500;
    width: 100%;
}
.stButton > button:hover {
    background-color: #008cc0 !important;
}

/* 7. Source Citation Box */
.source-box {
    background-color: #f1f5f9;
    border: 1px solid #e2e8f0;
    padding: 8px 12px;
    border-radius: 4px;
    font-size: 0.8rem;
    color: #475569 !important;
    margin-top: 10px;
    display: inline-block;
}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  LOAD VECTORSTORE
# ──────────────────────────────────────────────
@st.cache_resource
def load_vectorstore():
    if not os.path.exists(VECTORSTORE_DIR):
        return None
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )
    return Chroma(persist_directory=VECTORSTORE_DIR, embedding_function=embeddings)

def retrieve_context(query: str, vectorstore, k: int = 5):
    docs = vectorstore.similarity_search(query, k=k)
    context = "\n\n---\n\n".join([doc.page_content for doc in docs])
    sources = list({os.path.basename(doc.metadata.get("source", "Unknown")) for doc in docs})
    return context, sources

# ──────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏦 Virtual Assistant")
    st.markdown("---")
    
    if api_key:
        st.markdown("🟢 **System Online**")
    else:
        st.markdown("🔴 **System Offline (Missing API Key)**")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("Reset Session"):
        st.session_state.messages = []
        st.session_state.gemini_history = []
        st.rerun()
    
    st.markdown("---")
    # This is the toggle you asked about!
    show_sources = st.toggle("Display Data Sources", value=False)
    
    st.markdown("<br><br><br><br><small>© State Bank of India<br>Internal RAG Tool v1.2</small>", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  GUARDS & SETUP
# ──────────────────────────────────────────────
if not api_key:
    st.error("❌ GEMINI_API_KEY not found in .env")
    st.stop()

vectorstore = load_vectorstore()
if vectorstore is None:
    st.warning("⚠️ Knowledge base not found. Run `python ingest.py` first.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel(model_name="gemini-2.5-flash", system_instruction=SYSTEM_PROMPT)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "gemini_history" not in st.session_state:
    st.session_state.gemini_history = []

# ──────────────────────────────────────────────
#  UI HEADER
# ──────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🏦 SBI Retail Loan Assistant</h1>
    <p>Enterprise Retrieval-Augmented Generation (RAG) System</p>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  DISPLAY HISTORY
# ──────────────────────────────────────────────
for msg in st.session_state.messages:
    avatar = "👤" if msg["role"] == "user" else "🏦"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        # If the toggle is ON, show the sources from history
        if show_sources and msg.get("sources"):
             st.markdown(f"<div class='source-box'>🗎 Cited Documents: {', '.join(msg['sources'])}</div>", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  CHAT LOGIC
# ──────────────────────────────────────────────
if user_input := st.chat_input("Enter your query regarding SBI loan policies..."):
    
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🏦"):
        with st.spinner("Retrieving internal policy documents..."):
            try:
                # 1. Get Context
                context, sources = retrieve_context(user_input, vectorstore)

                # 2. Build Prompt
                rag_turn_prompt = f"CONTEXT:\n{context}\n\nUSER QUESTION: {user_input}"

                # 3. Start chat with existing clean history
                chat = model.start_chat(history=st.session_state.gemini_history)
                response = chat.send_message(rag_turn_prompt)
                answer = response.text

                # 4. Save clean history
                st.session_state.gemini_history.append({"role": "user", "parts": [user_input]})
                st.session_state.gemini_history.append({"role": "model", "parts": [answer]})
                
                st.markdown(answer)
                
                # If the toggle is ON, show the sources for this current answer
                if show_sources:
                    st.markdown(f"<div class='source-box'>🗎 Cited Documents: {', '.join(sources)}</div>", unsafe_allow_html=True)
                
                st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})

            except Exception as e:
                st.error(f"System Error: {e}")