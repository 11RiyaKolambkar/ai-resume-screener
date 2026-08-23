from flask import Flask, render_template, request
import os

from services.resume_parser import extract_text_from_pdf
from services.text_cleaner import preprocess_text
from services.resume_ranker import rank_resumes

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    selected = []
    rejected = []

    if request.method == "POST":
        job_desc = request.form["job_description"]
        files = request.files.getlist("resumes")

        resumes_text = []
        resume_names = []

        for file in files:
            if file.filename.endswith(".pdf"):
                path = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(path)

                text = extract_text_from_pdf(path)
                clean_text = preprocess_text(text)

                resumes_text.append(clean_text)
                resume_names.append(file.filename)

        results = rank_resumes(job_desc, resumes_text, resume_names)

        for r in results:
            if r["score"] >= 50:
                selected.append(r)
            else:
                rejected.append(r)

    return render_template("index.html", selected=selected, rejected=rejected)

if __name__ == "__main__":
    app.run(debug=True)
