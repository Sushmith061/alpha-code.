import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Language Translator")

text = st.text_area("Enter text")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "Spanish": "es"
}

source = st.selectbox("Source Language", languages.keys())
target = st.selectbox("Target Language", languages.keys())

if st.button("Translate"):
    translated = GoogleTranslator(
        source=languages[source],
        target=languages[target]
    ).translate(text)

    st.success(translated)
