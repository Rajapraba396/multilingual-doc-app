import streamlit as st
import easyocr
import cv2
from googletrans import Translator
import numpy as np

# Streamlit title
st.title("📄 Multilingual Document Understanding")
st.write("Upload any document (govt, prescription, etc.) → Extract text → Translate to your preferred language")

# Upload image
uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    # Convert to OpenCV format
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)

    # Show uploaded image
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # OCR
    reader = easyocr.Reader(['en'])  # supports English, add more like ['en','hi','ta']
    results = reader.readtext(image)

    extracted_text = " ".join([res[1] for res in results])
    st.subheader("📌 Extracted Text")
    st.write(extracted_text)

    # Translation
    target_lang = st.selectbox("Choose Language", ["English", "tamil", "french", "es", "de", "en"])
    translator = Translator()
    translated = translator.translate(extracted_text, dest=target_lang)

    st.subheader("🌍 Translated Text")
    st.write(translated.text)