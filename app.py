import streamlit as st
from rag.qa_chain import QAChain

# ---------------------------
# Page configuration
# ---------------------------
st.set_page_config(
    page_title="Multi-Modal RAG QA – Big Air Lab",
    layout="wide"
)

# ---------------------------
# Title & Description
# ---------------------------
st.title("📄 Multi-Modal Document QA System")
st.markdown(
    """
This application answers questions based on a complex IMF policy document  
using a **Retrieval-Augmented Generation (RAG)** pipeline.

**Document:** IMF Qatar Article IV Report  
**Modalities:** Text, Tables, OCR-ready Images
"""
)

# ---------------------------
# Initialize QA system
# ---------------------------
@st.cache_resource
def load_qa():
    return QAChain(top_k=5)

qa_system = load_qa()

# ---------------------------
# User Input
# ---------------------------
question = st.text_input(
    "Ask a question about the document:",
    placeholder="e.g., What are the key risks to Qatar’s economic outlook?"
)

ask_button = st.button("Get Answer")

# ---------------------------
# Run RAG
# ---------------------------
if ask_button and question.strip():
    with st.spinner("Retrieving relevant context and generating answer..."):
        result = qa_system.answer(question)

    # ---------------------------
    # Display Answer
    # ---------------------------
    st.subheader("✅ Answer")
    st.write(result["answer"])

    # ---------------------------
    # Display Sources
    # ---------------------------
    st.subheader("📌 Sources")
    if result["sources"]:
        for src in result["sources"]:
            st.write(f"- {src}")
    else:
        st.write("No explicit sources found.")

    # ---------------------------
    # Optional: Retrieved Context
    # ---------------------------
    with st.expander("🔍 Retrieved Context (for transparency)"):
        for i, ctx in enumerate(result["contexts"], start=1):
            st.markdown(f"**Chunk {i}**")
            st.write(ctx["content"])
            st.caption(f"Source: {ctx['metadata']['source']}")
            st.markdown("---")

elif ask_button:
    st.warning("Please enter a question.")
