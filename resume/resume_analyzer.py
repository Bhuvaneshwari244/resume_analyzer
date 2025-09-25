import tkinter as tk
from tkinter import filedialog
import fitz  # PyMuPDF
import spacy
import re
import os
from docx import Document

# Load spaCy NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except:
    print("❌ spaCy model 'en_core_web_sm' not found. Run: python -m spacy download en_core_web_sm")
    exit()

# --------------------- Text Extractors ---------------------

def extract_text_from_pdf(pdf_path):
    text = ""
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text += page.get_text()
    return text

def extract_text_from_docx(docx_path):
    doc = Document(docx_path)
    return "\n".join([para.text for para in doc.paragraphs])

# ------------------- Resume Details ------------------------

def extract_name_email(text):
    name = None
    email = None

    lines = text.strip().split('\n')
    for line in lines:
        if line.strip():
            name = line.strip()
            break

    email_match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    if email_match:
        email = email_match.group(0)

    return name, email

# --------------------- Keyword Engine ----------------------

def extract_job_keywords(job_description_text):
    doc = nlp(job_description_text.lower())
    keywords = set()

    # From noun_chunks
    for chunk in doc.noun_chunks:
        phrase = chunk.text.strip()
        phrase = re.sub(r'[^\w\s\-\/]', '', phrase)
        if 1 <= len(phrase.split()) <= 4:
            keywords.add(phrase.lower())

    # From individual tokens (catch HTML, CSS, etc.)
    for token in doc:
        if token.is_alpha and not token.is_stop and len(token.text.strip()) > 1:
            keywords.add(token.text.strip().lower())

    return keywords

def extract_skills(text, job_keywords):
    text_tokens = set(re.findall(r'\b[a-zA-Z0-9\-\+#]+\b', text.lower()))
    return job_keywords & text_tokens

# ----------------------- Analyzer --------------------------

def analyze_resume(resume_path, job_keywords):
    ext = os.path.splitext(resume_path)[1].lower()
    text = ""

    if ext == ".pdf":
        text = extract_text_from_pdf(resume_path)
    elif ext == ".docx":
        text = extract_text_from_docx(resume_path)
    else:
        print("❌ Unsupported file format.")
        return

    name, email = extract_name_email(text)
    matched_skills = extract_skills(text, job_keywords)
    missing_skills = job_keywords - matched_skills
    total = len(job_keywords)
    matched_count = len(matched_skills)
    match_score = (matched_count / total * 100) if total else 0

    # ---------------------- Output Report ----------------------

    print("\n" + "="*45)
    print("📝 RESUME ANALYSIS REPORT")
    print("="*45)
    print(f"👤 Name           : {name if name else 'N/A'}")
    print(f"📧 Email          : {email if email else 'N/A'}")
    print(f"✅ Skills Matched : {matched_count} / {total}")
    print(f"📊 Match Score    : {match_score:.2f}%")
    print("-"*45)

    print("✅ Matched Skills:")
    if matched_skills:
        for skill in sorted(matched_skills):
            print(f"  ✔ {skill}")
    else:
        print("  ✘ None matched.")

    print("\n❌ Missing Skills:")
    if missing_skills:
        for skill in sorted(missing_skills):
            print(f"  ✖ {skill}")
    else:
        print("  🎉 No skills missing!")

    print("="*45 + "\n")

# ----------------------- GUI ----------------------------

def select_resume_and_analyze():
    root = tk.Tk()
    root.withdraw()  # Hide the root window

    resume_path = filedialog.askopenfilename(
        title="Select Resume File",
        filetypes=[("PDF files", "*.pdf"), ("Word Documents", "*.docx")]
    )

    if not resume_path:
        print("⚠️ No file selected.")
        return

    try:
        with open("job_description.txt", "r", encoding="utf-8") as f:
            jd_text = f.read()
    except FileNotFoundError:
        print("❌ 'job_description.txt' not found.")
        return

    job_keywords = extract_job_keywords(jd_text)
    analyze_resume(resume_path, job_keywords)

if __name__ == "__main__":
    select_resume_and_analyze()
