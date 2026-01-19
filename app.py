import streamlit as st
from googletrans import Translator

# Page configuration
st.set_page_config(page_title="Language Translation Tool", page_icon="🌍")

st.title("🌍 Language Translation Tool")
st.write("CodeAlpha AI Internship – Task 1")

translator = Translator()

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-cn",
    "Japanese": "ja"
}

text = st.text_area("Enter text to translate")

source_lang = st.selectbox("Select Source Language", languages.keys())
target_lang = st.selectbox("Select Target Language", languages.keys())

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text")
    else:
        translated = translator.translate(
            text,
            src=languages[source_lang],
            dest=languages[target_lang]
        )
        st.success("Translated Text:")
        st.write(translated.text)
