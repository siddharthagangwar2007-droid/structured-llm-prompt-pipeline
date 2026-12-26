# Structured LLM Prompt Pipeline & JSON Extractor

## Project Overview
This project extracts structured information from a PDF resume using Google's Gemini API and Pydantic.

## Features
- PDF text extraction using PyPDF.
- LLM-based resume information extraction.
- Structured JSON output using Pydantic.
- Environment variable management using Python dotenv.
- Saves extracted information into `extracted_resume.json`.

## Technologies Used
- Python
- Google Gemini API
- Pydantic
- PyPDF
- Python-dotenv

## Project Structure
```text
AI INTERNSHIP/
├── main.py
├── README.md
├── .env
├── .gitignore
├── extracted_resume.json
└── resume.pdf
```

## How to Run
1. Install dependencies:
   `pip install google-genai pydantic python-dotenv pypdf`
2. Add your Gemini API key to `.env`.
3. Run:
   `python main.py`
4. Enter the PDF resume path when prompted.

## Output
The program generates `extracted_resume.json` containing structured resume information.

## Security
API keys and personal resume files should not be uploaded publicly to GitHub.
