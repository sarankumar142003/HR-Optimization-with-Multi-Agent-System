# HR Optimization with Multi-Agent System

## 📌 Project Overview

HR Optimization with Multi-Agent System is a Generative AI-based recruitment automation project developed using Python, CrewAI, Groq LLM, and Streamlit.

The system automates important recruitment activities by analyzing job descriptions, extracting candidate information from resumes, matching candidates with job requirements, ranking multiple candidates, and generating role-specific interview questions.

## 🎯 Project Objectives

- Automate the resume screening process.
- Extract important information from job descriptions and resumes.
- Identify suitable candidates based on job requirements.
- Generate candidate matching scores.
- Rank candidates based on their suitability.
- Generate interview questions for shortlisted candidates.

## 🤖 AI Agents

1. **Job Description Analysis Agent** – Extracts required skills, qualifications, and experience from the job description.
2. **Resume Analysis Agent** – Extracts education, technical skills, projects, and experience from candidate resumes.
3. **Candidate Matching Agent** – Compares candidate profiles with job requirements and generates matching scores.
4. **Ranking Agent** – Ranks multiple candidates based on their matching results.
5. **Interview Question Generation Agent** – Generates interview questions based on the job role and candidate profile.

## ⚙️ Technologies Used

- Python
- CrewAI
- Groq LLM
- openai-gpt-oss-20b
- Streamlit
- PyPDF
- NLP
- JSON
- python-dotenv

## 🔄 Project Workflow

1. Enter the job description.
2. Upload multiple candidate resumes in PDF format.
3. Extract important information from each resume.
4. Analyze and match candidate profiles with job requirements.
5. Generate matching scores and skill-gap reports.
6. Rank all candidates based on their suitability.
7. Generate role-specific interview questions.
8. Display the recruitment analysis through the Streamlit interface.

## 📂 Project Structure

```text
HR_Optimization/
│
├── agent/
│   ├── job_description_agent.py
│   ├── resume_analysis_agent.py
│   ├── matching_agent.py
│   ├── ranking_agent.py
│   └── interview_agent.py
│
├── task/
│   ├── job_description_task.py
│   ├── resume_analysis_task.py
│   ├── matching_task.py
│   ├── ranking_task.py
│   └── interview_task.py
│
├── resume_tools.py
├── crew.py
├── main.py
├── .env
└── requirements.txt
```

## 🚀 Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd HR_Optimization
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure the Groq API key**

Create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key
```

**5. Run the application**

```bash
streamlit run main.py
```

## 💡 Key Features

- Multi-agent recruitment automation.
- Multiple PDF resume uploads.
- Automated resume information extraction.
- AI-powered candidate matching.
- Candidate matching scores and ranking.
- Skill-gap identification.
- Automatic interview question generation.
- Interactive Streamlit dashboard.

## 🎓 Project Outcome

This project demonstrates how Generative AI and multi-agent systems can simplify recruitment workflows, reduce manual resume screening, and help HR teams identify suitable candidates efficiently.

## 👨‍💻 Developed Using

Python | CrewAI | Groq LLM | Streamlit | NLP
