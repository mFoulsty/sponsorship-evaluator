# sponsorship_app.py
import streamlit as st
import pandas as pd
from datetime import datetime
import os

# --- App setup ---
st.set_page_config(page_title="Sponsorship Evaluator", page_icon="🤝", layout="centered")
st.title("🤝 Sponsorship Proposal Evaluator")
st.write("Use this tool to quickly assess whether a sponsorship aligns with your brand objectives.")

# --- Input Section ---
st.header("🔍 Proposal Inputs")

proposal_name = st.text_input("Proposal Name or Event", "Example Sponsorship")
audience_match = st.slider("Audience Match (0–10)", 0, 10, 5)
brand_values_alignment = st.slider("Brand Values Alignment (0–10)", 0, 10, 5)
cost_effectiveness = st.slider("Cost Effectiveness (0–10)", 0, 10, 5)
exposure_level = st.slider("Exposure Level (0–10)", 0, 10, 5)

st.header("🏢 Brand Information (Optional)")
target_audience = st.text_input("Target Audience", "young professionals")
brand_values = st.text_area("Brand Values (comma-separated)", "innovation, sustainability")
budget_limit = st.number_input("Budget Limit ($)", min_value=0, value=50000, step=1000)

# --- Evaluation Logic ---
def evaluate_sponsorship(proposal):
    weights = {
        "audience_match": 0.4,
        "brand_values_alignment": 0.3,
        "cost_effectiveness": 0.2,
        "exposure_level": 0.1
    }

    score = (
        proposal["audience_match"] * weights["audience_match"]
        + proposal["brand_values_alignment"] * weights["brand_values_alignment"]
        + proposal["cost_effectiveness"] * weights["cost_effectiveness"]
        + proposal["exposure_level"] * weights["exposure_level"]
    )

    max_score = 10 * sum(weights.values())
    percentage = (score / max_score) * 100

    if percentage >= 80:
        decision = "✅ Highly aligned – worth pursuing"
    elif percentage >= 60:
        decision = "🟡 Partially aligned – consider with conditions"
    else:
        decision = "❌ Not aligned – probably not worth it"

    return round(percentage, 2), decision


# --- Evaluate Button ---
if st.button("Evaluate Proposal"):
    proposal = {
        "audience_match": audience_match,
        "brand_values_alignment": brand_values_alignment,
        "cost_effectiveness": cost_effectiveness,
        "exposure_level": exposure_level,
    }

    score, decision = evaluate_sponsorship(proposal)

    st.subheader("📊 Evaluation Result")
    st.metric(label="Overall Alignment Score", value=f"{score}%")
    st.success(decision if "✅" in decision else decision)

    # --- Save Results ---
    result_data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Proposal Name": proposal_name,
        "Audience Match": audience_match,
        "Brand Values Alignment": brand_values_alignment,
        "Cost Effectiveness": cost_effectiveness,
        "Exposure Level": exposure_level,
        "Overall Score (%)": score,
        "Decision": decision,
        "Target Audience": target_audience,
        "Brand Values": brand_values,
        "Budget Limit": budget_limit
    }

    file_name = "sponsorship_results.csv"

    # Check if file exists, then append or create new
    if os.path.exists(file_name):
        existing_df = pd.read_csv(file_name)
        new_df = pd.concat([existing_df, pd.DataFrame([result_data])], ignore_index=True)
    else:
        new_df = pd.DataFrame([result_data])

    new_df.to_csv(file_name, index=False)

    st.success(f"✅ Saved result to `{file_name}`")

    # Display summary table
    st.subheader("📁 All Saved Evaluations")
    st.dataframe(new_df.tail(10))  # show last 10 entries

st.markdown("---")
st.caption("Prototype tool – scoring logic can be replaced with your actual evaluation algorithm.")
