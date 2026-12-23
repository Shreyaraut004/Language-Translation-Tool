# 🌍 Language Translation Tool

A simple web-based Language Translation Tool built using **Python and Streamlit**. It allows users to translate text between multiple languages using the MyMemory Translation API.

## ✨ Features

- Translate text between multiple languages.
- Supports English, Hindi, Marathi, French, Spanish, German, Japanese, Chinese, Arabic, and more.
- Simple and user-friendly Streamlit interface.
- Download translated text as a `.txt` file.
- Displays error messages if translation fails.
- Supports automatic online translation through the MyMemory API.

## 🛠️ Technologies Used

- Python 3.13
- Streamlit
- Requests
- MyMemory Translation API

## 📁 Project Structure

```text
01_Language_Translation_Tool/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Language-Translation-Tool
```

### 3. Install dependencies

```bash
py -3.13 -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -3.13 -m streamlit run app.py
```

### 5. Open in browser

Visit:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Open the application.
2. Select the source language.
3. Select the target language.
4. Enter the text you want to translate.
5. Click the **Translate** button.
6. View the translated result.
7. Download the translation as a text file if required.

## 🌐 API Information

This project uses the **MyMemory Translation API**.

API endpoint:

https://api.mymemory.translated.net/get

The API requires an internet connection and has free usage limits. Translation availability depends on the API service.

## ⚠️ Limitations

- Requires an active internet connection.
- Free API usage is limited.
- Translation accuracy may vary depending on the language and context.
- Not recommended for confidential or sensitive information.

## 🎯 Project Objective

The objective of this project is to develop a beginner-friendly language translation application that demonstrates the integration of Python, APIs, and Streamlit to solve a real-world communication problem.

## 👩‍💻 Developed As

AI Internship Mini Project

**Technologies:** Python | Streamlit | REST API | MyMemory

---

⭐ If you find this project useful, feel free to star the repository!
