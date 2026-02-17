import pdfplumber
from nlp_processing import extract_skills
from resume_scoring import score_resume
from database import save_candidate


def extract_text_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


# Testing module independently
if __name__ == "__main__":

    job_skills = ["python","machine learning","sql","autocad"]

    resume_text = extract_text_from_pdf("resumes/sample_resume.pdf")

    skills = extract_skills(resume_text)

    score, matched = score_resume(skills, job_skills)

    print("Skills:", skills)
    print("Score:", score)
    print("Matched:", matched)

    save_candidate("Sample Resume", skills, score)
