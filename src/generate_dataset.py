import pandas as pd
import os

DATA_PATH = "data/test_inputs.csv"

def generate_dataset():
    os.makedirs("data", exist_ok=True)

    samples = [
        {"task_id": 1, "input_text": "Write a professional email asking for a meeting with HR."},
        {"task_id": 2, "input_text": "Summarize this text: Artificial Intelligence is changing industries rapidly."},
        {"task_id": 3, "input_text": "Convert this into bullet points: Data Science involves statistics, coding, and business."},
        {"task_id": 4, "input_text": "Explain Machine Learning to a 10-year-old."},
        {"task_id": 5, "input_text": "Generate a LinkedIn post about learning SQL for data analytics."},
        {"task_id": 6, "input_text": "Rewrite this sentence in formal tone: I want a job urgently."},
        {"task_id": 7, "input_text": "Create a short motivational quote about hard work."},
        {"task_id": 8, "input_text": "Give 5 interview questions for a Data Analyst role."},
        {"task_id": 9, "input_text": "Write a customer support reply for delayed delivery."},
        {"task_id": 10, "input_text": "Explain what RAG is in simple terms."}
    ]

    df = pd.DataFrame(samples)
    df.to_csv(DATA_PATH, index=False)
    print(f"✅ Dataset saved at: {DATA_PATH}")

if __name__ == "__main__":
    generate_dataset()
