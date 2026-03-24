# resume_parser.py

import os
from docx import Document
import PyPDF2


def read_txt(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"Error reading TXT file {file_path}: {e}")
        return ""


def read_docx(file_path):
    try:
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        print(f"Error reading DOCX file {file_path}: {e}")
        return ""


def read_pdf(file_path):
    try:
        text = ""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"Error reading PDF file {file_path}: {e}")
        return ""


def extract_text(file_path):
    if file_path.endswith(".txt"):
        return read_txt(file_path)
    elif file_path.endswith(".docx"):
        return read_docx(file_path)
    elif file_path.endswith(".pdf"):
        return read_pdf(file_path)
    else:
        print(f"Unsupported file format: {file_path}")
        return ""


def parse_resumes(folder_path):
    resumes = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        text = extract_text(file_path)

        if text.strip() == "":
            print(f"Empty or unreadable file: {file_name}")
            continue

        resumes.append({
            "file_name": file_name,
            "text": text.lower()  # convert to lowercase for matching
        })

    return resumes