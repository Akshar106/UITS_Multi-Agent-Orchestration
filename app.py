import streamlit as st
from orchestrator import main_agent

st.set_page_config(page_title="Multi-Agent RAG", layout="centered")

st.title("Multi-Agent RAG System")
st.caption("Similarity-based agent routing with validation")

query = st.text_area("Enter your query")

if st.button("Submit") and query.strip():
    result = main_agent(query)

    st.subheader("Agent Scores")
    st.json(result["scores"])

    st.subheader(f"Selected Agent: {result['agent']}")
    st.subheader(f"Status: {result['status']}")

    st.subheader("Answer")
    st.write(result["response"])
