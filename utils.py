import streamlit as st

# ----------------------------------
# Prompt Quality Scoring Engine
# ----------------------------------

def calculate_prompt_score(prompt):

    score = 92

    if len(prompt) > 300:
        score += 2

    if len(prompt) > 500:
        score += 2

    if "Audience" in prompt:
        score += 1

    if "Requirements" in prompt:
        score += 1

    if "Constraints" in prompt:
        score += 1

    if "Examples" in prompt:
        score += 1

    return min(score, 100)

# ----------------------------------
# Score Display
# ----------------------------------

def show_quality_score(prompt):

    score = calculate_prompt_score(prompt)

    if score >= 98:
        status = "🏆 Outstanding Prompt"
    elif score >= 95:
        status = "⭐ Excellent Prompt"
    elif score >= 90:
        status = "✅ Very Good Prompt"
    else:
        status = "👍 Good Prompt"

    st.metric(
        label="Prompt Quality Score",
        value=f"{score}/100"
    )

    st.success(status)