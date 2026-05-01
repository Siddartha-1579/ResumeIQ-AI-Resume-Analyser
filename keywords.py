"""
Role-specific keyword definitions, weights, and scoring rubrics.
Each role contains:
  - core_skills     : Must-have technical keywords (high weight)
  - tools           : Frameworks, libraries, platforms
  - soft_skills     : Non-technical but valued competencies
  - bonus_keywords  : Differentiating / advanced keywords (bonus points)
  - ats_keywords    : Flat list used for ATS scan
  - project_ideas   : Suggested projects to add if missing
"""

ROLE_PROFILES = {
    "AI/ML Intern": {
        "core_skills": [
            "machine learning", "deep learning", "neural network",
            "python", "numpy", "pandas", "scikit-learn",
            "data preprocessing", "feature engineering", "model training",
            "regression", "classification", "clustering",
        ],
        "tools": [
            "tensorflow", "pytorch", "keras", "huggingface",
            "jupyter", "matplotlib", "seaborn", "opencv",
            "nlp", "natural language processing", "computer vision",
            "transformers", "bert", "gpt", "llm",
            "mlflow", "wandb", "dvc", "docker",
        ],
        "soft_skills": [
            "research", "problem solving", "analytical",
            "communication", "teamwork", "documentation",
        ],
        "bonus_keywords": [
            "reinforcement learning", "generative ai", "diffusion model",
            "large language model", "rag", "fine-tuning", "quantization",
            "kaggle", "arxiv", "published", "paper", "research paper",
            "aws", "gcp", "azure", "cloud",
        ],
        "ats_keywords": [
            "machine learning", "deep learning", "python", "tensorflow",
            "pytorch", "scikit-learn", "numpy", "pandas", "nlp",
            "computer vision", "neural network", "data science",
            "model deployment", "feature engineering", "kaggle",
            "jupyter notebook", "matplotlib", "seaborn", "keras",
            "data preprocessing", "classification", "regression",
        ],
        "project_ideas": [
            "Build an end-to-end ML pipeline with MLflow experiment tracking",
            "Train a custom NLP model for text classification or sentiment analysis",
            "Implement a computer vision project using CNNs (object detection / image segmentation)",
            "Create a Kaggle competition submission with public leaderboard score",
            "Build a RAG-based Q&A chatbot using LangChain + a vector database",
            "Deploy a model as a REST API using FastAPI + Docker",
        ],
        "weights": {
            "core_skills": 0.45,
            "tools": 0.25,
            "soft_skills": 0.10,
            "bonus_keywords": 0.10,
            "formatting": 0.10,
        },
    },

    "Data Analyst Intern": {
        "core_skills": [
            "sql", "python", "data analysis", "excel",
            "data visualization", "statistical analysis", "statistics",
            "data cleaning", "exploratory data analysis", "eda",
            "reporting", "dashboards", "kpi", "metrics",
        ],
        "tools": [
            "tableau", "power bi", "looker", "google data studio",
            "pandas", "numpy", "matplotlib", "seaborn", "plotly",
            "mysql", "postgresql", "sqlite", "bigquery",
            "google sheets", "pivot table", "vlookup",
            "r", "rstudio", "spss", "jupyter",
        ],
        "soft_skills": [
            "attention to detail", "analytical thinking",
            "data storytelling", "communication", "business acumen",
            "problem solving", "critical thinking",
        ],
        "bonus_keywords": [
            "a/b testing", "hypothesis testing", "regression analysis",
            "forecasting", "cohort analysis", "funnel analysis",
            "etl", "data pipeline", "dbt", "airflow",
            "aws", "gcp", "azure", "snowflake",
        ],
        "ats_keywords": [
            "sql", "python", "tableau", "power bi", "excel",
            "data visualization", "pandas", "statistics",
            "data cleaning", "exploratory data analysis",
            "dashboard", "reporting", "kpi", "bigquery",
            "matplotlib", "seaborn", "mysql", "postgresql",
            "business intelligence", "data-driven",
        ],
        "project_ideas": [
            "Build an interactive Tableau / Power BI dashboard from a public dataset",
            "Conduct end-to-end EDA on a business dataset with actionable insights report",
            "Write complex SQL queries for a real-world database schema (window functions, CTEs)",
            "Implement A/B test analysis with statistical significance testing in Python",
            "Create an automated reporting pipeline with Python + Pandas + PDF export",
            "Scrape, clean, and analyse a dataset; present findings in a GitHub-hosted report",
        ],
        "weights": {
            "core_skills": 0.40,
            "tools": 0.30,
            "soft_skills": 0.10,
            "bonus_keywords": 0.10,
            "formatting": 0.10,
        },
    },

    "Web Developer Intern": {
        "core_skills": [
            "html", "css", "javascript", "responsive design",
            "git", "version control", "api", "rest api",
            "web development", "frontend", "backend",
        ],
        "tools": [
            "react", "vue", "angular", "next.js", "node.js",
            "express", "django", "flask", "fastapi",
            "typescript", "tailwind", "bootstrap", "sass",
            "mongodb", "postgresql", "mysql", "firebase",
            "github", "docker", "vercel", "netlify",
            "webpack", "vite", "graphql", "jwt",
        ],
        "soft_skills": [
            "ui/ux", "design thinking", "collaboration",
            "agile", "scrum", "communication", "problem solving",
        ],
        "bonus_keywords": [
            "pwa", "web assembly", "three.js", "webgl",
            "ci/cd", "testing", "jest", "cypress",
            "accessibility", "wcag", "seo", "performance optimization",
            "microservices", "aws", "gcp", "azure",
        ],
        "ats_keywords": [
            "html", "css", "javascript", "react", "node.js",
            "typescript", "git", "rest api", "responsive design",
            "next.js", "tailwind css", "mongodb", "postgresql",
            "frontend development", "backend development",
            "web development", "agile", "docker", "github",
        ],
        "project_ideas": [
            "Build a full-stack CRUD application with React + Node.js + PostgreSQL",
            "Create a PWA (Progressive Web App) with offline support and push notifications",
            "Develop a portfolio site deployed on Vercel with CI/CD via GitHub Actions",
            "Build a real-time chat app using WebSockets / Socket.io",
            "Implement a REST or GraphQL API with authentication (JWT/OAuth)",
            "Contribute to an open-source project and link the merged PR on your resume",
        ],
        "weights": {
            "core_skills": 0.40,
            "tools": 0.30,
            "soft_skills": 0.10,
            "bonus_keywords": 0.10,
            "formatting": 0.10,
        },
    },

    "Cybersecurity Intern": {
        "core_skills": [
            "network security", "cybersecurity", "linux",
            "python", "vulnerability assessment", "penetration testing",
            "firewall", "encryption", "cryptography", "authentication",
            "security analysis", "incident response", "risk assessment",
        ],
        "tools": [
            "kali linux", "wireshark", "nmap", "metasploit",
            "burp suite", "nessus", "splunk", "siem",
            "snort", "suricata", "openvas", "nikto",
            "bash", "powershell", "tcpdump", "hashcat",
            "vpn", "ids", "ips", "soc",
        ],
        "soft_skills": [
            "analytical thinking", "attention to detail",
            "documentation", "ethical hacking", "problem solving",
            "critical thinking", "report writing",
        ],
        "bonus_keywords": [
            "ceh", "oscp", "cissp", "comptia security+",
            "ctf", "capture the flag", "tryhackme", "hackthebox",
            "owasp", "zero trust", "devsecops", "cloud security",
            "malware analysis", "reverse engineering", "forensics",
            "aws security", "azure security", "gcp security",
        ],
        "ats_keywords": [
            "cybersecurity", "network security", "penetration testing",
            "linux", "python", "vulnerability assessment", "wireshark",
            "nmap", "kali linux", "encryption", "firewall",
            "siem", "splunk", "incident response", "ctf",
            "ethical hacking", "owasp", "risk assessment",
            "security analysis", "bash scripting",
        ],
        "project_ideas": [
            "Set up a home lab with VMs and perform penetration testing (document findings)",
            "Participate in CTF competitions and add writeups to a GitHub / blog",
            "Build a network packet analyser or port scanner tool in Python",
            "Complete TryHackMe / HackTheBox paths and include certification badges",
            "Conduct a vulnerability assessment report on a sample web application",
            "Implement a log analysis pipeline using Splunk or ELK Stack",
        ],
        "weights": {
            "core_skills": 0.40,
            "tools": 0.30,
            "soft_skills": 0.10,
            "bonus_keywords": 0.10,
            "formatting": 0.10,
        },
    },
}

# Resume quality signals (positive & negative)
POSITIVE_SIGNALS = [
    "github", "linkedin", "portfolio", "deployed", "production",
    "open source", "contributed", "publication", "research",
    "award", "hackathon", "internship", "freelance", "certified",
    "optimized", "improved", "reduced", "increased", "built",
    "designed", "developed", "led", "managed", "automated",
]

NEGATIVE_SIGNALS = [
    "responsible for", "helped with", "assisted in",
    "familiar with", "exposure to", "knowledge of",
    "references available", "objective:", "hobbies:",
]

SECTION_HEADERS = [
    "experience", "education", "skills", "projects",
    "certifications", "achievements", "publications",
    "summary", "objective", "contact",
]
