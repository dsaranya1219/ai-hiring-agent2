import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title(" AI Hiring Agent")

# Step 1: Input skills
skills = st.text_input("Enter candidate skills (e.g. Python, ML)")

if st.button("Start Interview"):
    res = requests.post(f"{API_URL}/start_interview", json={"skills": skills})

    if res.status_code == 200:
        questions = res.json()["questions"]
        st.session_state["questions"] = questions.split("\n")
        st.session_state["answers"] = [""] * len(st.session_state["questions"])

# Step 2: Show questions
if "questions" in st.session_state:
    st.subheader("Interview Questions")

    for i, q in enumerate(st.session_state["questions"]):
        if q.strip():
            st.write(f"{q}")
            st.session_state["answers"][i] = st.text_area(
                f"Your Answer {i + 1}", key=f"ans_{i}"
            )

    # Step 3: Evaluate
    if st.button("Submit Answers"):
        st.subheader("Evaluation Results")

        for i, q in enumerate(st.session_state["questions"]):
            ans = st.session_state["answers"][i]

            if ans.strip():
                res = requests.post(
                    f"{API_URL}/evaluate",
                    json={
                        "candidate_id": "demo_user",
                        "question": q,
                        "answer": ans
                    }
                )

                if res.status_code == 200:
                    st.write(f"### Question {i + 1}")
                    st.write(res.json()["evaluation"])
                    st.write("---")