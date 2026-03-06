from flask import Flask, render_template, request
from utils.parser import extract_resume_text
from utils.skills import extract_skills
from utils.ranking import rank_resumes

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():

    results = []

    if request.method == "POST":

        job_description = request.form["jobdesc"]

        files = request.files.getlist("resumes")

        resume_texts = []
        resumes_data = []

        for file in files:

            text = extract_resume_text(file)

            skills = extract_skills(text)

            resume_texts.append(text)

            resumes_data.append({
                "name": file.filename,
                "skills": skills
            })

        ranking = rank_resumes(job_description, resume_texts)

        for idx, score in ranking:

            resumes_data[idx]["score"] = round(score*100,2)
            results.append(resumes_data[idx])

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)