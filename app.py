import streamlit as st

st.title("RAG AI Demo")
st.write("Upload a document and ask questions!")

# File uploader
uploaded_file = st.file_uploader("Choose a document", type=["txt", "pdf"])
if uploaded_file:
    st.write(f"File uploaded: {uploaded_file.name}")

# User question
question = st.text_input("Ask a question about the document:")
if question and uploaded_file:
    st.write(f"Question: {question}")
    # Placeholder for your RAG AI response
    st.write("Response: [Your RAG AI model output here]")
