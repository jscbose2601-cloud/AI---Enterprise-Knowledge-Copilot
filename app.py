import streamlit as st
from pypdf import PdfReader
def extract_chunks(files,chunk_size=800,overlap=150):
  chunks = []
  for file in files:
    text = ""
    if file.name.endswith(".pdf"):
      pdf = PdfReader(file)
      for page in pdf.pages:
        text += page.extract_text() or ""
    elif file.name.endswith(".txt"):
      text = file.read().decode("utf-8")
      text = text.replace("\n", " ")
      step = chunk_size - overlap
      for i in range (0,len(text),step):
        chunk = text[i:i + chunk_size]
        if chunk.strip():
          chunks.append(chunk)
        return chunks
st.set_page_config(
  page_title="AI Knowledge Copilot",
  page_icon="🤖",
  layout = "wide"
)
st.title("🤖AI Enterprise Knowledge copilot")
st.write("Welcome! Our AI project is starting.")
question = st.text_input("Ask Your Question?")
uploaded_files = st.file_uploader(
  "Upload your pdf documents",
  type=["pdf"],
  accept_multiple_files=True
)
if uploaded_files:
  chunks = extract_chunks(uploaded_files)
  st.success("Document Chunking Successfull!")
  st.write("chunks type:",type(chunks))
  st.write("chunks value:",chunks)
  st.write("Total chunks:",len(chunks))
  st.subheader("First chunk preview")
  if chunks:
    st.write(chunks[0])
  else:
    st.warning("no text found in uploaded document")
  for uploaded_file in uploaded_files:
    reader = PdfReader(uploaded_file)
    full_text = ""
    for page in reader.pages:
      full_text +=page.extract_text() or ""
    st.success("pdf read successfully")
    with st.expander("view extracted text"):
      st.text(full_text)
if question:
  st.write("Your question:",question)
