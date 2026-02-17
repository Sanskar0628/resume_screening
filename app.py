from flask import Flask, render_template, request
import os
from extract_text import extract_text_from_pdf
from nlp_processing import extract_skills
from resume_scoring import score_resume
from database import save_candidate

app = Flask(__name__)

job_skills = ["python", "machine learning", "sql", "autocad"]

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        file = request.files["resume"]
        filepath = os.path.join("resumes", file.filename)
        file.save(filepath)

        text = extract_text_from_pdf(filepath)
        skills = extract_skills(text)
        score, matched = score_resume(skills, job_skills)

        save_candidate(file.filename, skills, score)

        return f"Skills: {skills} <br> Score: {score:.2f}%"

    return '''
        <h2>Upload Resume</h2>
        <form method="POST" enctype="multipart/form-data">
            <input type="file" name="resume">
            <input type="submit">
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)
