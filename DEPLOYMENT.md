# 🚀 Deployment Guide — ResumeXtract AI Pro

This guide covers deploying ResumeXtract AI Pro to **Streamlit Community
Cloud** (free, recommended) as well as general notes for other hosting
options.

---

## Option 1: Streamlit Community Cloud (Recommended)

Streamlit Community Cloud offers free hosting directly from a GitHub
repository.

### Step 1 — Push the project to GitHub

```bash
cd ResumeXtract-AI-Pro
git init
git add .
git commit -m "Initial commit: ResumeXtract AI Pro"
git branch -M main
git remote add origin https://github.com/harshinijs138-svg/ResumeXtract-AI-Pro.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **"New app"**.
3. Select:
   - **Repository:** `harshinijs138-svg/ResumeXtract-AI-Pro`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Click **"Deploy"**.
5. Streamlit Cloud will automatically install everything listed in
   `requirements.txt` and launch the app.
6. Your app will be live at a URL like:
   `https://resumextract-ai-pro.streamlit.app`

### Step 3 — Verify the deployment

- Confirm the **Home** page loads with the premium dark theme.
- Upload a sample PDF resume on the **Resume Parser** page to confirm
  parsing works end-to-end.
- Check that charts render correctly on **ATS Analyzer** and **Skill Analyzer**.

---

## Configuration Files Used for Deployment

| File | Purpose |
|------|---------|
| `requirements.txt` | Declares all Python dependencies for the cloud build |
| `.streamlit/config.toml` | Sets the dark theme, disables usage stats, sets upload limits |
| `app.py` | Entry point Streamlit Cloud will run (`streamlit run app.py`) |

No secrets, API keys, or external services are required — the entire app
runs fully self-contained with local, in-memory processing.

---

## Option 2: Other Hosting Platforms

The app is a standard Streamlit application and can also be deployed to:

- **Render** — create a Web Service, set the start command to:
  ```bash
  streamlit run app.py --server.port $PORT --server.address 0.0.0.0
  ```
- **Railway** — same start command as above; Railway auto-detects Python apps.
- **Docker (any cloud provider)** — example minimal Dockerfile:

  ```dockerfile
  FROM python:3.11-slim
  WORKDIR /app
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  COPY . .
  EXPOSE 8501
  CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
  ```

- **Hugging Face Spaces** — select the "Streamlit" SDK when creating a new
  Space and push this repository directly.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| App fails to build | Confirm `requirements.txt` versions are available on PyPI; try removing pinned versions |
| PDF text not extracting | The uploaded PDF may be a scanned image with no text layer — OCR is out of scope for this build |
| Styling looks broken | Ensure `assets/style.css` was included in the deployment (check `.gitignore` isn't excluding it) |
| App is slow on first load | Normal for Streamlit Cloud "cold starts" — subsequent loads will be faster |

---

## 👩‍💻 Maintainer

**Harshini J** — [github.com/harshinijs138-svg](https://github.com/harshinijs138-svg)
