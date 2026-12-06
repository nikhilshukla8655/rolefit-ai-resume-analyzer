# RoleFit · AI Resume & Job Description Analyzer

An applied AI web application that extracts structured profile signals from PDF resumes and evaluates alignment against target job descriptions—generating an ATS-style compatibility score, missing keyword insights, actionable revision recommendations, and a tailored professional summary.



**Live Demo:** [Launch RoleFit on Streamlit Community Cloud](https://rolefit-ai-resume-analyzer-bcfge4yzmmfk2ldzdl77b9.streamlit.app/)

## Key Features

- **PDF Document Extraction (`PyMuPDF`):** Extracts and cleans multi-page text from uploaded PDF resumes while catching empty or image-only files early.
- **Schema-Validated AI Evaluation (`Gemini` + `Pydantic`):** Uses `gemini-3.5-flash-lite` with strict Pydantic structured outputs (`ResumeAnalysis`) so scores, extracted entities, and feedback follow a reliable JSON contract.
- **Multi-Domain Role Search (`role_templates.py`):** Includes a searchable selector across Data Science, Applied AI, Software Engineering, Product, Marketing, Finance, HR, and Operations—plus support for pasting any custom job description.
- **Interactive Assessment & Export (`Streamlit`):** Displays alignment scores, semantic verdict badges, missing keyword chips, extracted experience/projects, and a one-click Markdown report download (`.md`).

## Project Structure

```text
project-3-ai-resume-analyzer/
├── app.py               # Streamlit web interface & custom styling
├── resume_parser.py     # PDF text extraction and cleanup (PyMuPDF)
├── resume_analyzer.py   # Pydantic schema & Gemini evaluation pipeline
├── role_templates.py    # Searchable multi-industry job description templates
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
└── README.md