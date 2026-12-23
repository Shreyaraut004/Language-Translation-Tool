# Language Translation Tool
A Streamlit translation app using `deep-translator` (Google Translate service).

## Features
- Source and target language selection, including automatic source detection.
- Translation display and text-file download.
- Basic validation and error handling.

## Run
```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown in the terminal, usually http://localhost:8501.

## Workflow
1. User enters text and selects languages.
2. The app sends the text to the online translation service.
3. The translated result is displayed and can be downloaded.

## Limitations
Requires internet access; translation quality varies by language and context. Text is sent to an external service, so do not enter sensitive information.
