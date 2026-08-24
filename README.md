# 📄 AI Resume Analyzer

An AI-powered web application that analyzes a candidate's resume against a job description and provides useful insights such as matching skills, missing skills, strengths, resume improvement suggestions, and interview questions.

## 🚀 Features

- Upload resume as a PDF
- Extract resume text automatically
- Enter a job description
- Analyze resume using an LLM
- Generate a resume match score
- Identify matching skills
- Identify missing skills
- Highlight candidate strengths
- Provide resume improvement suggestions
- Generate interview questions
- Simple and interactive Streamlit interface

## 🛠️ Technologies Used

- Python
- LangChain
- Groq API
- GPT-OSS-20B
- Streamlit
- PyPDF

## 🏗️ Architecture

```text
User
  ↓
Streamlit Web Interface
  ↓
PDF Resume
  ↓
PyPDF Text Extraction
  ↓
Resume + Job Description
  ↓
LangChain Prompt
  ↓
Groq API
  ↓
GPT-OSS-20B
  ↓
AI Resume Analysis
  ↓
Streamlit UI