import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_questions(skills):
    return """1. What is Python?
2. Explain Machine Learning.
3. What is overfitting?"""


def evaluate_answer(question, answer):
    return {
        "evaluation": f"""
Correctness: 7/10
Depth: 6/10
Originality: 5/10
AI Generated: No - Answer seems human-like.

(Temporary mock evaluation)
"""
    }