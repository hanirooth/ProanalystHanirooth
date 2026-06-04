import streamlit as st
import time

from rag import retrieve
from llm import ask_llm

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Upwork AI Copilot",
    page_icon="🚀",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e293b,
        #0c4a6e
    );
}

/* Header */

.main-title{
    text-align:center;
    font-size:60px;
    font-weight:800;
    color:#38bdf8;
    margin-bottom:5px;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:30px;
}

/* Cards */

.card{
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    padding:20px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.15);
    margin-bottom:20px;
    color:white;
}

.block-container{
    padding-top:2rem;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# HEADER
# -----------------------------------

st.markdown("""
<div class="main-title">
🚀 Upwork AI Copilot
</div>

<div class="subtitle">
Enterprise Documentation Intelligence Engine
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# FEATURE CARDS
# -----------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("🔍 Semantic Search")

with c2:
    st.info("🧠 RAG Powered")

with c3:
    st.info("⚡ Llama 3.1")

with c4:
    st.info("📚 ChromaDB")

st.divider()

# -----------------------------------
# WELCOME MESSAGE
# -----------------------------------

st.markdown("""
### 👋 Welcome

Ask questions about:

- OAuth Authentication
- Client Credentials Grant
- Authorization Code Flow
- Access Tokens
- Refresh Tokens
- Upwork API Documentation
""")

# -----------------------------------
# USER INPUT
# -----------------------------------

query = st.chat_input(
    "Ask anything about Upwork APIs..."
)

# -----------------------------------
# PROCESS QUERY
# -----------------------------------

if query:

    with st.spinner("🔍 Searching documentation..."):

        start_time = time.time()

        docs = retrieve(query)

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        answer = ask_llm(
            context=context,
            question=query
        )

        latency = round(
            time.time() - start_time,
            2
        )

    # -----------------------------------
    # QUESTION
    # -----------------------------------

    st.markdown("## 👤 Your Question")

    st.markdown(
        f"""
        <div class="card">
        {query}
        </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------
    # ANSWER
    # -----------------------------------

    st.markdown("## 🤖 AI Assistant")

    st.markdown(
        f"""
        <div class="card">
        {answer}
        </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------
    # ANALYTICS
    # -----------------------------------

    st.markdown("## 📊 Analytics")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "Retrieved Chunks",
            len(docs)
        )

    with m2:
        st.metric(
            "Response Time",
            f"{latency}s"
        )

    with m3:
        st.metric(
            "Model",
            "Llama 3.1"
        )

    # -----------------------------------
    # SOURCES
    # -----------------------------------

    st.markdown("## 📚 Retrieved Sources")

    for i, doc in enumerate(docs, start=1):

        with st.expander(
            f"Source Chunk {i}",
            expanded=False
        ):

            st.code(
                doc.page_content,
                language="text"
            )

# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Built using LangChain • ChromaDB • DeepInfra • Llama 3.1 • Streamlit"
)