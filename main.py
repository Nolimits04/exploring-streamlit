import streamlit as st
from google import genai
from google.genai import types

client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

# Load PDF once and cache it
if "pdf_bytes" not in st.session_state:
    with open("book-of-short-stories.pdf", "rb") as f:
        st.session_state.pdf_bytes = f.read()

st.title("PDF Chatbot")

query = st.chat_input("Ask something about the PDF...")
if query:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(
                data=st.session_state.pdf_bytes, mime_type="application/pdf"
            ),
            query,
        ],
    )
    st.chat_message("user").write(query)
    st.chat_message("assistant").write(response.text)
