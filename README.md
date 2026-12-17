# AI Resume Screening & Candidate Ranking

Paste a job description, upload resumes, and get every candidate ranked with **matched skills, missing skills and a match score**.

**Live demo:** https://resume-screening-kainat.vercel.app (click *Try with sample resumes* to see it without uploading anything)

## Features

- Reads **PDF, DOCX and TXT** resumes
- Detects **60+ technical and soft skills**, including multi-word skills (*machine learning*, *REST API*) and common aliases (*nodejs* → Node.js, *postgres* → PostgreSQL)
- Ranks candidates by a blended score:
  - **60% skill coverage**: share of the job's required skills found in the resume
  - **40% text similarity**: TF-IDF (1–2 word n-grams) cosine similarity to the job description
- Shows each candidate's **matched / missing / extra skills** and a verdict (Strong match, Possible fit, Weak match)
- Built-in **sample job and resumes** for a one-click demo
- Input validation: file type, empty files, scanned PDFs without text, 4 MB upload limit
- Responsive dark UI with animated score bars

## Tech stack

Python · Flask · scikit-learn (TF-IDF, cosine similarity) · PyPDF2 · python-docx · HTML/CSS/JS

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Project structure

```
app.py              Flask routes, validation
samples.py          Demo job description and resumes
utils/parser.py     Text extraction from PDF / DOCX / TXT
utils/skills.py     Skill dictionary and matching
utils/ranking.py    TF-IDF similarity and scoring
templates/          Page template
static/style.css    Styles
```

## Author

**Kainat Iqbal**, Full Stack Developer & QA
