from flask import Flask, render_template, request

from samples import SAMPLE_JOB, SAMPLE_RESUMES
from utils.parser import extract_resume_text
from utils.ranking import score_candidates
from utils.skills import extract_skills

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4 * 1024 * 1024  # 4 MB per request
ALLOWED = (".pdf", ".docx", ".txt")


def empty_context():
    return {"results": [], "job": "", "job_skills": [], "errors": [], "sample": False}


@app.route("/", methods=["GET", "POST"])
def index():
    ctx = empty_context()
    if request.method != "POST":
        return render_template("index.html", **ctx)

    if request.form.get("sample"):
        ctx["sample"] = True
        job = SAMPLE_JOB
        candidates = [{"name": n, "text": t} for n, t in SAMPLE_RESUMES]
    else:
        job = request.form.get("jobdesc", "").strip()
        candidates = []
        for f in request.files.getlist("resumes"):
            if not f or not f.filename:
                continue
            if not f.filename.lower().endswith(ALLOWED):
                ctx["errors"].append(f"{f.filename}: only PDF, DOCX or TXT files are supported.")
                continue
            try:
                text = extract_resume_text(f)
            except Exception:
                ctx["errors"].append(f"{f.filename}: this file could not be read.")
                continue
            if not text.strip():
                ctx["errors"].append(f"{f.filename}: no readable text found (is it a scanned image?).")
                continue
            candidates.append({"name": f.filename, "text": text})
        if not job:
            ctx["errors"].append("Please paste a job description.")
        if not candidates and not ctx["errors"]:
            ctx["errors"].append("Please upload at least one resume.")

    ctx["job"] = job
    if job and candidates:
        job_skills = extract_skills(job)
        for c in candidates:
            c["skills"] = extract_skills(c["text"])
        ctx["job_skills"] = job_skills
        ctx["results"] = score_candidates(job, job_skills, candidates)
    return render_template("index.html", **ctx)


@app.errorhandler(413)
def too_large(_):
    ctx = empty_context()
    ctx["errors"] = ["Files are too large. Keep the total upload under 4 MB."]
    return render_template("index.html", **ctx), 413


if __name__ == "__main__":
    app.run(debug=True)
