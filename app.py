from fastapi import FastAPI
from pydantic import BaseModel
from interview import generate_questions, evaluate_answer
from db import save_interview

app = FastAPI()

class SkillsInput(BaseModel):
    skills: str

class EvalInput(BaseModel):
    candidate_id: str
    question: str
    answer: str

@app.post("/start_interview")
def start_interview(data: SkillsInput):
    questions = generate_questions(data.skills)
    return {"questions": questions}

@app.post("/evaluate")
def evaluate(data: EvalInput):
    result = evaluate_answer(data.question, data.answer)
    save_interview(data.candidate_id, data.question, data.answer, result)
    return result

@app.get("/")
def home():
    return {"message": "Backend is running"}