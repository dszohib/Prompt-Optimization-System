import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

DATA_PATH = "data/test_inputs.csv"
OUTPUT_PATH = "outputs/prompt_results.csv"
