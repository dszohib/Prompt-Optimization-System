import pandas as pd
import os
from tqdm import tqdm

from src.prompt_variants import PROMPT_VARIANTS
from src.llm_engine import call_llm
from src.evaluator import score_output
from src.config import DATA_PATH, OUTPUT_PATH

def run_experiment():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv(DATA_PATH)

    results = []

    for _, row in tqdm(df.iterrows(), total=len(df), desc="Running Prompt Tests"):
        task_id = row["task_id"]
        input_text = row["input_text"]

        for prompt_name, template in PROMPT_VARIANTS.items():
            final_prompt = template.format(input_text=input_text)

            output = call_llm(final_prompt)
            score = score_output(output)

            results.append({
                "task_id": task_id,
                "prompt_name": prompt_name,
                "input_text": input_text,
                "output_text": output,
                "score": score
            })

    results_df = pd.DataFrame(results)
    results_df.to_csv(OUTPUT_PATH, index=False)

    print(f"✅ Experiment completed. Results saved at: {OUTPUT_PATH}")

if __name__ == "__main__":
    run_experiment()
