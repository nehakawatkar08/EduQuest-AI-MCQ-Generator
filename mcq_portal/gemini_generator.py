from google import genai
import json
import random
import os
from .text_chunker import (
    chunk_text
)
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

def generate_chunk_mcqs(
        chunk,
        count):

    prompt = f"""
Generate {count} high-quality MCQs for Class 11–12 science students.

Include:
- Conceptual questions
- Application-based questions
- Numerical questions when formulas exist
- Exam-oriented questions

Avoid:
- Trivial fill-in-the-blanks
- Repeated questions
- Ambiguous wording

Requirements:

- Class 11 and 12 science level
- Mix conceptual questions
- Application questions
- Numerical questions if possible
- 4 options
- 1 correct answer

Return ONLY JSON.

[
 {{
   "question":"...",
   "options":[
      "...",
      "...",
      "...",
      "..."
   ],
   "answer":"..."
 }}
]

Notes:

{chunk}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace(
            "```json",
            ""
        )

        text = text.replace(
            "```",
            ""
        )

    try:

        return json.loads(
            text
        )

    except:

        print(
            "JSON ERROR"
        )

        return []


def generate_mcqs(
        text,
        total_mcqs):

    chunks = chunk_text(
        text
    )

    all_mcqs = []

    chunk_count = len(
        chunks
    )

    mcqs_per_chunk = max(
        5,
        total_mcqs // chunk_count
    )

    for chunk in chunks:

        chunk_mcqs = generate_chunk_mcqs(
            chunk,
            mcqs_per_chunk
        )

        all_mcqs.extend(
            chunk_mcqs
        )

    random.shuffle(
        all_mcqs
    )

    return all_mcqs[
        :total_mcqs
    ]
