import streamlit as st
from google import genai
import sys

st.write("Enter a prompt")
prompt = st.text_input("")

client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

if prompt:
    with st.spinner("Thinking..."):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        st.write(response.text)
