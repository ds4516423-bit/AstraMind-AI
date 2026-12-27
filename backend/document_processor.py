import os
import io
import re
from pypdf import PdfReader
from docx import Document
import pandas as pd
from PIL import Image

def extract_text(file_name, file_data, gemini_client=None):
    """
    Extract text from PDF, DOCX, TXT, CSV, and Images.
    For images, Gemini Vision is used (if available).
    """
    ext = os.path.splitext(file_name)[1].lower()
    text = ""

    try:
        if ext == '.pdf':
            reader = PdfReader(io.BytesIO(file_data))
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        elif ext == '.docx':
            doc = Document(io.BytesIO(file_data))
            for para in doc.paragraphs:
                text += para.text + "\n"

        elif ext in ['.txt', '.md']:
            text = file_data.decode('utf-8', errors='ignore')

        elif ext == '.csv':
            df = pd.read_csv(io.BytesIO(file_data))
            # Convert each row to a readable text line
            for _, row in df.iterrows():
                row_text = " | ".join([f"{col}: {val}" for col, val in row.items()])
                text += row_text + "\n"

        elif ext in ['.png', '.jpg', '.jpeg']:
            if gemini_client:
                image = Image.open(io.BytesIO(file_data))
                prompt = "Extract all readable text from this image. Output only the extracted text."
                response = gemini_client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[prompt, image]
                )
                text = response.text
            else:
                text = "Image processing requires Gemini API connection."
    except Exception as e:
        print(f"Error extracting text from {file_name}: {e}")

    return text


def split_document(text, chunk_size=1000, overlap=150):
    """
    Split text into chunks with overlap.
    """
    chunks = []
    if not text:
        return chunks

    start = 0
    length = len(text)

    while start < length:
        end = min(start + chunk_size, length)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end == length:
            break

        start = end - overlap

    return chunks
