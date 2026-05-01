# 🎯 ResumeIQ — AI Resume Analyser

**🌐 Live Demo:** [https://resumeiq-ai-resume-analyser-lejppdlmiplt5njpcmfiis.streamlit.app/](https://resumeiq-ai-resume-analyser-lejppdlmiplt5njpcmfiis.streamlit.app/)

> A recruiter-grade resume analysis tool for internship applicants. Upload your PDF resume, select a target role, and receive a detailed scorecard with ATS keyword matching, skill-gap analysis, and personalised improvement suggestions — all in a polished Streamlit dashboard.


---

## ✨ Features

| Feature | Details |
|---|---|
| **Resume Scoring** | Weighted score out of 100 with grade (A–F) |
| **Role-specific analysis** | AI/ML · Data Analyst · Web Dev · Cybersecurity |
| **ATS Keyword Scan** | Simulates applicant-tracking-system keyword match % |
| **Skill Gap Analysis** | Matched vs missing core skills and tools (pill tags) |
| **Bonus Keyword Detection** | Advanced / differentiating keywords rewarded |
| **Radar Chart** | Five-dimension skill radar (Plotly) |
| **Quality Signals** | Detects action verbs, GitHub links, weak phrases |
| **Section Detector** | Checks for all key resume sections |
| **Project Ideas** | 6 role-specific project suggestions to strengthen the resume |
| **Resume Tips** | Personalised, explainable suggestions based on gaps |
| **Dark Dashboard UI** | Syne + DM Sans typography, card layout, progress bars |
| **Error Handling** | Catches invalid / scanned PDFs with clear error messages |

---

## 🗂 Project Structure

```
resume_analyzer/
│
├── app.py               # Streamlit UI — dashboard, charts, layout
├── analyzer.py          # Core engine — PDF extraction, scoring, NLP matching
├── keywords.py          # Role profiles, keyword lists, scoring weights
├── requirements.txt     # Python dependencies
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/resume-analyser.git
cd resume-analyser
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

The app opens automatically at **http://localhost:8501**

---

## 🎯 Supported Roles

| Role | Core Keywords Focus |
|---|---|
| **AI/ML Intern** | Python, PyTorch, TensorFlow, NLP, Computer Vision, Scikit-learn |
| **Data Analyst Intern** | SQL, Tableau, Power BI, Pandas, Statistics, EDA |
| **Web Developer Intern** | HTML/CSS, JavaScript, React, Node.js, REST API, Git |
| **Cybersecurity Intern** | Linux, Penetration Testing, Wireshark, Kali, SIEM, CTF |

---

## 📊 Scoring Methodology

The total score (0–100) is a **weighted sum** of five components:

| Component | AI/ML | Data Analyst | Web Dev | Cybersec |
|---|---|---|---|---|
| Core Skills | 45 % | 40 % | 40 % | 40 % |
| Tools & Frameworks | 25 % | 30 % | 30 % | 30 % |
| Soft Skills | 10 % | 10 % | 10 % | 10 % |
| Bonus / Advanced | 10 % | 10 % | 10 % | 10 % |
| Resume Quality | 10 % | 10 % | 10 % | 10 % |

**Resume Quality** sub-score rewards:
- Appropriate word count (300–700 words)
- Presence of action verbs, GitHub/LinkedIn links, certifications
- Quantified achievements (numbers with % / × / +)
- Penalises passive phrases like *"responsible for"*, *"familiar with"*

**ATS Match** is a separate flat keyword-density metric (not part of the 100-point score) that simulates how applicant-tracking systems scan resumes.

---

## 🛠 Tech Stack

- **[Streamlit](https://streamlit.io)** — web app framework
- **[pdfplumber](https://github.com/jsvine/pdfplumber)** — primary PDF text extraction
- **[PyPDF2](https://pypdf2.readthedocs.io)** — fallback PDF extraction
- **[Pandas](https://pandas.pydata.org)** — data structuring for display
- **[Plotly](https://plotly.com/python/)** — radar chart, gauge, bar chart

---

## 📝 Adding / Editing Roles

All keyword lists and scoring weights live in **`keywords.py`**. To add a new role:

```python
ROLE_PROFILES["DevOps Intern"] = {
    "core_skills": ["docker", "kubernetes", "linux", "ci/cd", ...],
    "tools":       ["jenkins", "github actions", "terraform", ...],
    "soft_skills": ["collaboration", "documentation", ...],
    "bonus_keywords": ["helm", "argocd", "prometheus", ...],
    "ats_keywords": [...],          # flat list for ATS scan
    "project_ideas": [...],         # 6 project suggestions
    "weights": {
        "core_skills": 0.40,
        "tools": 0.30,
        "soft_skills": 0.10,
        "bonus_keywords": 0.10,
        "formatting": 0.10,
    },
}
```

---

## ⚠️ Limitations

- Works with **text-based PDFs only** (not scanned images / photos of resumes).
- Keyword matching is **case-insensitive whole-word** — no synonym expansion.
- ATS simulation is an approximation, not a real ATS engine.

---

## 📄 Resume Line (for your CV)

> **AI Resume Analyser** · Python · Streamlit · NLP  
> Built a full-stack resume analysis web application that performs ATS keyword simulation, skill-gap analysis, and weighted scoring (0–100) across four internship domains. Features a dark-themed Streamlit dashboard with Plotly radar/gauge charts, role-specific keyword profiles, and personalised improvement recommendations.

---

## 📃 License

MIT — free to use, modify, and distribute.
