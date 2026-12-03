import streamlit as st
st.set_page_config(
  page_title="AI Knowledge Copilot",
  page_icon="🤖"
)
st.title("🤖AI Enterprise Knowledge copilot")
st.write("Welcome! Our AI project is starting.")
question = st.text_input("Ask Your Question?")
if question:
  st.write("Your question:",question)
