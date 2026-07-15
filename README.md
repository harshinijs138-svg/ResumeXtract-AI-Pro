# 🧠 ResumeXtract AI Pro

**AI-powered resume analysis, parsing, and ATS intelligence platform**

Developed by **Harshini J** · B.Tech CSE (Applied AI) · [github.com/harshinijs138-svg](https://github.com/harshinijs138-svg)

---

## ✨ Overview

ResumeXtract AI Pro is a premium, full-featured Streamlit web application that
parses PDF resumes, extracts structured candidate data, and delivers
recruiter-grade ATS (Applicant Tracking System) intelligence — all through a
polished dark glassmorphism dashboard UI.

Built as an internship-ready portfolio project, it demonstrates practical
skills in Python, text/NLP-style extraction with regex, data visualization,
and full-stack Streamlit application design.

---

## 🚀 Core Features

- 📄 Upload single or multiple PDF resumes
- 👤 Extract name, email, and phone number
- 🧩 Extract technical skills (categorized)
- 🎓 Extract education details
- 💼 Extract work experience
- 🛠️ Extract projects
- 📜 Extract certifications
- 🔗 Extract LinkedIn / GitHub profile links
- 🗂️ View all parsed results in dashboard cards

## 💎 Premium Features

- 🎯 **ATS Score Calculator** — transparent, explainable 0–100 score
- 💪 **Resume Strength Meter** — weighted section-based quality score
- 🚫 **Missing Skills Detector** — compare against real job role requirements
- 🧭 **Job Role Match Score** — percentage skill overlap with target roles
- 📊 **Skill Category Analysis** — visual breakdown by skill domain
- 💡 **Resume Improvement Suggestions** — rule-based, actionable tips
- 🔑 **Keyword Frequency Chart** — most frequent resume keywords
- 🤖 **Candidate Summary Generator** — auto-generated profile summary
- ⬇️ **CSV & JSON Export** — download parsed data for any resume or all at once
- 📥 **Multi-Resume Upload** — batch parse many resumes at once
- ⚖️ **Compare Candidates** — side-by-side ATS & strength comparison
- 🔍 **Search & Filter** — find candidates by name, skill, or filename

---

## 🖥️ Pages

| # | Page | Description |
|---|------|-------------|
| 1 | 🏠 Home | Landing page with feature overview |
| 2 | 📄 Resume Parser | Upload & view structured extraction results |
| 3 | 🎯 ATS Analyzer | ATS score gauge + strength meter breakdown |
| 4 | 🧩 Skill Analyzer | Skill categories, job match, keyword frequency |
| 5 | 📊 Candidate Dashboard | Search, filter, and compare all candidates |
| 6 | 💡 Resume Suggestions | Improvement tips + AI-style summary |
| 7 | ⬇️ Download Reports | Export data as CSV / JSON |
| 8 | 👩‍💻 About Developer | Project & developer information |

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **Streamlit** — web application framework
- **pdfplumber** & **PyPDF2** — PDF text extraction (with automatic fallback)
- **Regex (re)** — contact info, section, and skill extraction
- **pandas** — tabular data handling & CSV export
- **Plotly** — interactive charts (gauges, pies, bar charts, donuts)

---

## 📂 Folder Structure

```
ResumeXtract-AI-Pro/
├── app.py                      # Main Streamlit entry point (navigation + routing)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── DEPLOYMENT.md                # Deployment instructions
├── .streamlit/
│   └── config.toml             # Streamlit theme & server config
├── assets/
│   └── style.css                # Premium dark glassmorphism theme
├── sample_data/
│   └── README.md                 # Notes on testing with sample resumes
└── modules/
    ├── __init__.py
    ├── parser.py                # PDF extraction + regex field extraction
    ├── ats_scorer.py             # ATS score, strength meter, job match, suggestions
    ├── charts.py                 # Plotly chart builders (themed)
    ├── skill_data.py              # Skill database & job role requirements
    ├── ui_components.py           # Reusable glass-card / chip / progress UI helpers
    ├── utils.py                   # Session state + CSV/JSON export helpers
    └── pages/
        ├── __init__.py
        ├── home.py
        ├── resume_parser.py
        ├── ats_analyzer.py
        ├── skill_analyzer.py
        ├── candidate_dashboard.py
        ├── resume_suggestions.py
        ├── download_reports.py
        └── about_developer.py
```

---

## ⚙️ Installation & Local Setup

1. **Clone or unzip the project**
   ```bash
   cd ResumeXtract-AI-Pro
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. Open the URL shown in your terminal (typically `http://localhost:8501`).

---

## 📖 How to Use

1. Go to **Resume Parser** and upload one or more PDF resumes.
2. Click **Parse Resume(s)** — extraction and scoring runs automatically.
3. Explore **ATS Analyzer** and **Skill Analyzer** for detailed insights.
4. Visit **Candidate Dashboard** to search, filter, and compare candidates.
5. Check **Resume Suggestions** for actionable improvement tips.
6. Export data anytime from **Download Reports** as CSV or JSON.

> **Note:** All processing happens in memory during your session — no resume
> data is stored permanently or sent to any third-party server.

---

## ☁️ Deployment

See [`DEPLOYMENT.md`](DEPLOYMENT.md) for step-by-step Streamlit Community
Cloud deployment instructions.

---

## 👩‍💻 Developer

**Harshini J**
B.Tech CSE (Applied AI)
GitHub: [github.com/harshinijs138-svg](https://github.com/harshinijs138-svg)

---

## 📄 License

This project is built for educational and portfolio purposes (internship
submission, GitHub showcase, and resume/LinkedIn demonstration).
