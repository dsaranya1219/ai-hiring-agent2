import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

def save_interview(candidate_id, question, answer, result):
    data = {
        "candidate_id": candidate_id,
        "question": question,
        "answer": answer,
        "evaluation": result
    }

    supabase.table("interviews").insert(data).execute()