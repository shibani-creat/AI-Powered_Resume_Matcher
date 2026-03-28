# AI-Powered Smart Resume & Job Matching System

An end-to-end web application that leverages Natural Language Processing, Vector Databases (FAISS), and Large Language Models (OpenAI) to intelligently match candidate resumes (PDFs) with job descriptions.

## Features

- **Upload Resume (PDF):** Extracts raw text from uploaded multi-page PDF documents.
- **Skills Extraction:** Uses SpaCy NLP (or regex fallback) to extract distinct skills and technical entities from resumes.
- **Semantic Job Matching:** Vectorizes job descriptions and resume skills using `sentence-transformers` and matches them via `FAISS` to calculate a semantic match percentage.
- **AI Improvement Suggestions:** Integrates with OpenAI API to provide actionable candidate profile improvements based on identified missing skills.
- **Interactive Web UI:** A clean, modern Flask + Vanilla UI matching system.

## Project Structure

```text
├── app.py                  # Main Flask Server
├── requirements.txt        # Python Dependencies
├── .env.example            # Environment variables template
├── README.md               # You are here
├── utils                   # Backend AI & Logic Utilities
│   ├── __init__.py
│   ├── llm_helper.py       # OpenAI ChatCompletion wrapper
│   ├── matcher.py          # Sentence-transformer + FAISS logic
│   ├── nlp_processor.py    # SpaCy NLP chunking & skill extraction
│   └── pdf_extractor.py    # PyPDF2 text extraction
├── static                  # Static Frontend Assets
│   ├── css
│   │   └── style.css       # Clean, modern UI styles
│   └── js
│       └── script.js       # Fetch API logic
└── templates
    └── index.html          # HTML structure
```

## Setup & Running Locally

### 1. Prerequisites
- Python 3.8+
- An OpenAI API Key

### 2. Environment Setup

Copy the example environment variables file and insert your API credentials:
```bash
cp .env.example .env
```
Open `.env` and add your OpenAI Key: `OPENAI_API_KEY=sk-...`

### 3. Installation

Install the required Python dependencies:
```bash
pip install -r requirements.txt
```

*(Optional)* Download the SpaCy English NLP model for substantially better candidate skills extraction:
```bash
python -m spacy download en_core_web_sm
```

### 4. Running the App

Start the Flask server:
```bash
python app.py
```

The server will begin running on `http://127.0.0.1:5000`. Navigate to this URL in your web browser.

### 5. Using the Application
1. Click **Upload Resume** to select a candidate PDF.
2. Paste the target **Job Description** into the text box.
3. Click **Analyze Match**. The backend will embed the text, query the FAISS database, generate an LLM response, and return the dashboard view!
