import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translation Tool", page_icon="🌍")
st.title("🌍 Language Translation Tool")
st.write("Translate text between supported languages.")
@st.cache_data
def languages():
    return GoogleTranslator().get_supported_languages(as_dict=True)
langs = languages()
names = sorted(langs)
a, b = st.columns(2)
with a:
    source = st.selectbox("Source language", ["auto"] + names)
with b:
    target = st.selectbox("Target language", names, index=names.index("english") if "english" in names else 0)
text = st.text_area("Enter text", height=160)
if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Enter some text first.")
    else:
        try:
            src = "auto" if source == "auto" else langs[source]
            result = GoogleTranslator(source=src, target=langs[target]).translate(text)
            st.subheader("Translation")
            st.text_area("Translated text", value=result or "", height=160)
            st.download_button("Download .txt", result or "", file_name="translation.txt")
        except Exception as e:
            st.error(f"Translation failed. Check your internet connection. Details: {e}")
st.caption("Uses an online translation service. Do not submit confidential text.")
