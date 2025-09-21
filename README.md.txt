# 📄 Multilingual Document Understanding

This project is a **Streamlit web app** that:
- Extracts text from uploaded documents (government forms, prescriptions, etc.) using OCR
- Translates the extracted text into any user-selected language
- Lets users download the translated text

---

## 🚀 Features
- Upload any document image (JPG/PNG)
- OCR using EasyOCR
- Translate using Google Translate API (via `googletrans`)
- Choose output language (Hindi, Tamil, English, French, etc.)
- Download results as `.txt` or `.docx`

---

## 🛠️ Installation (Local)
```bash
git clone https://github.com/YOUR-USERNAME/multilingual-doc-understanding.git
cd multilingual-doc-understanding
pip install -r requirements.txt
streamlit run app.py
