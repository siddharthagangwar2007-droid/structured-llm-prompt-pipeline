
import os
import json
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from typing import List
from pypdf import PdfReader

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API Key not found!")

client = genai.Client(api_key=api_key)


class ResumeData(BaseModel):
    name: str
    email: str
    skills: List[str]
    experience: str


def extract_pdf_text(pdf_path):

    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_resume_data(text):

    prompt = f"""
    Extract resume information.

    Required fields:
    1. Name
    2. Email
    3. Skills
    4. Experience

    Do not invent missing information.
    Resume:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": ResumeData,
        },
    )

    return ResumeData.model_validate_json(response.text)


if __name__ == "__main__":

    pdf_path = input("Enter PDF resume path: ").strip().strip('"')

    if not os.path.isfile(pdf_path):
        print("Error: PDF file not found!")
    elif not pdf_path.lower().endswith(".pdf"):
        print("Error: Please select a PDF file!")
    else:
        try:
            resume_text = extract_pdf_text(pdf_path)

            if not resume_text.strip():
                raise ValueError(
                    "No readable text found. This may be a scanned PDF."
                )

            result = extract_resume_data(resume_text)

            print("\nAI Resume Extraction Result:\n")

            print(json.dumps(
                result.model_dump(),
                indent=4
            ))

            with open("extracted_resume.json", "w", encoding="utf-8") as file:
                json.dump(
                    result.model_dump(),
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            print("\nJSON file saved successfully!")

        except Exception as e:
            print("Error:", e)

