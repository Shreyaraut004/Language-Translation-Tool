
import streamlit as st
import requests

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text between supported languages.")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Bengali": "bn",
    "Gujarati": "gu",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Portuguese": "pt",
    "Russian": "ru"
}

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Target language",
        list(languages.keys()),
        index=2
    )

text = st.text_area("Enter your text", height=160)

if st.button("Translate", type="primary"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif len(text.encode("utf-8")) > 500:
        st.warning("Please enter shorter text (maximum 500 bytes).")

    else:
        try:
            with st.spinner("Translating..."):

                url = "https://api.mymemory.translated.net/get"

                params = {
                    "q": text,
                    "langpair": (
                        f"{languages[source]}|{languages[target]}"
                    )
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=20
                )

                response.raise_for_status()
                data = response.json()

                if data.get("responseStatus") != 200:
                    raise Exception(
                        data.get("responseDetails", "Translation unavailable")
                    )

                result = data["responseData"]["translatedText"]

            st.subheader("Translation")
            st.text_area(
                "Translated text",
                value=result,
                height=160
            )

            st.download_button(
                "Download translation",
                data=result,
                file_name="translation.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Translation failed: {e}")

st.caption(
    "Powered by MyMemory Translation API. "
    "Do not submit confidential text."
)
