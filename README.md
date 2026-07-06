# 🧠 EduQuest – AI MCQ Generator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-Framework-092E20?style=for-the-badge&logo=django)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-blue?style=for-the-badge&logo=google)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap)
![AI Powered](https://img.shields.io/badge/AI-Powered-success?style=for-the-badge)

### Transform Study Notes into Intelligent MCQs using Google Gemini AI

Generate high-quality multiple-choice questions directly from PDF notes with AI-powered explanations, answer keys, and quiz generation.

</div>

---

# 📖 Overview

EduQuest is an AI-powered educational platform that automatically generates multiple-choice questions (MCQs) from uploaded PDF study materials.

Instead of manually preparing quizzes, educators and students can upload their notes, and Google Gemini AI analyzes the content to generate meaningful questions, four answer options, correct answers, and explanations within seconds.

The platform significantly reduces question paper preparation time while ensuring high-quality educational assessments.

---

# ✨ Features

## 📄 PDF Upload

- Upload study notes
- Upload lecture materials
- Upload books
- Upload handwritten converted PDFs

---

## 📚 Intelligent Text Extraction

Supports extracting text using

- PyPDF2
- pdfplumber

with automatic cleaning and preprocessing.

---

## 🤖 AI MCQ Generation

Google Gemini AI analyzes uploaded content and generates

- Multiple Choice Questions
- Four Options
- Correct Answer
- Question Difficulty
- AI-generated Explanation

---

## 📝 Automatic Question Paper

Generate complete quizzes instantly.

Includes

- Objective Questions
- Randomized Questions
- Randomized Options

---

## ✅ Answer Key Generation

Automatically creates

- Correct Answers
- Answer Keys
- AI Explanations

No manual checking required.

---

## 📑 PDF Export

Generate downloadable

- Question Paper PDF
- Answer Key PDF

for printing or online exams.

---

## 🎯 Teacher Dashboard

Teachers can

- Upload Notes
- Generate Questions
- Download Question Papers
- Download Answer Keys
- Manage Generated Quizzes

---

## 🎓 Student Benefits

Students can

- Practice unlimited quizzes
- Learn from explanations
- Improve preparation
- Self-assess knowledge

---

# 🏗️ System Workflow

```
Upload PDF
      │
      ▼
Extract Text
(PyPDF2/pdfplumber)
      │
      ▼
Clean Text
(Regular Expressions)
      │
      ▼
Google Gemini AI
      │
      ▼
Generate MCQs
      │
      ▼
Create Answer Key
      │
      ▼
Display Quiz
      │
      ▼
Download PDF
```

---

# 🚀 Core Features

- AI Question Generation
- PDF Text Extraction
- Automated Answer Keys
- Question Randomization
- Quiz Generation
- PDF Export
- Responsive UI
- Secure API Integration

---

# 🛠 Technology Stack

## Backend

- Python
- Django

## Artificial Intelligence

- Google Gemini API
- google-generativeai

## Frontend

- HTML5
- CSS3
- Bootstrap
- JavaScript

## PDF Processing

- PyPDF2
- pdfplumber

## Data Handling

- pandas

## Utilities

- random
- re

## Database

- SQLite (Development)
- MySQL (Production Ready)

---

# 📚 Python Libraries

| Library | Purpose |
|----------|----------|
| PyPDF2 | PDF Text Extraction |
| pdfplumber | Advanced PDF Parsing |
| google-generativeai | Google Gemini Integration |
| pandas | Data Handling |
| random | Question Randomization |
| re | Text Cleaning |
| Django | Backend Framework |

---

# 📂 Project Structure

```
EduQuest/

├── accounts/
├── mcq_engine/
├── mcq_generator/
├── mcq_portal/
├── static/
├── templates/
├── pdfs/
├── manage.py
├── requirements.txt
├── .env
└── db.sqlite3
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/nehakawatkar08/EduQuest-AI-MCQ-Generator.git
```

---

## Navigate

```bash
cd EduQuest-AI-MCQ-Generator
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run Migrations

```bash
python manage.py migrate
```

---

## Start Server

```bash
python manage.py runserver
```

Visit

```
http://127.0.0.1:8000
```

---

# 🔒 Security

- Environment Variables
- API Key Protection
- Secure AI Requests
- Input Validation
- Prompt Sanitization
- Secure File Uploads

---

# 💡 Use Cases

Ideal for

- Schools
- Colleges
- Universities
- Coaching Institutes
- Teachers
- Online Learning Platforms
- Students
- Competitive Exam Preparation

---

# 🌟 Advantages

- Saves Hours of Manual Work
- AI-powered Question Generation
- High Accuracy
- Fast Quiz Creation
- Printable Question Papers
- Automatic Answer Keys
- Better Learning Experience
- Scalable Architecture

---

# 📈 Future Enhancements

- Bloom's Taxonomy Classification
- Difficulty Level Selection
- Image-based Questions
- Subject-wise AI Models
- Multi-language Support
- Student Analytics Dashboard
- Online Test Portal
- AI Adaptive Learning

---

# 📸 Screenshots

Add screenshots of

- Login Page
- Dashboard
- Upload PDF
- Generated Questions
- Answer Key
- Download PDF

inside

```
screenshots/
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create Feature Branch

```bash
git checkout -b feature-name
```

3. Commit Changes

```bash
git commit -m "Added feature"
```

4. Push Branch

```bash
git push origin feature-name
```

5. Create Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👩‍💻 Developer

### Neha Kawatkar

Software Developer

Python Developer | AI Integration | Django Developer

📧 Email: nehakawathkar@gmail.com

🔗 LinkedIn: https://linkedin.com/in/neha-kawatkar-a53573244

🐙 GitHub: https://github.com/nehakawatkar08

---

<div align="center">

### ⭐ If you found this project useful, please consider giving it a Star!

**Built with ❤️ using Python, Django, and Google Gemini AI**

</div>
