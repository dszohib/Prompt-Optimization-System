import streamlit as st
import pandas as pd
import os

OUTPUT_PATH = "outputs/prompt_results.csv"

st.set_page_config(page_title="Prompt Optimization Dashboard", layout="wide")

st.title("🚀 Prompt Optimization System (A/B Testing)")
st.write("Compare prompt variants and identify the best-performing prompt.")

if not os.path.exists(OUTPUT_PATH):
    st.error("❌ Results file not found. Please run src/run_experiment.py first.")
    st.stop()

df = pd.read_csv(OUTPUT_PATH)

st.subheader("📌 Raw Prompt Results")
st.dataframe(df, use_container_width=True)

st.subheader("🏆 Prompt Leaderboard")

leaderboard = df.groupby("prompt_name")["score"].mean().reset_index()
leaderboard = leaderboard.sort_values(by="score", ascending=False)

st.table(leaderboard)

st.subheader("🔍 Filter by Prompt")
prompt_choice = st.selectbox("Select Prompt", df["prompt_name"].unique())

filtered_df = df[df["prompt_name"] == prompt_choice]
st.dataframe(filtered_df, use_container_width=True)

st.subheader("📊 Score Distribution")
st.bar_chart(df.groupby("prompt_name")["score"].mean())
