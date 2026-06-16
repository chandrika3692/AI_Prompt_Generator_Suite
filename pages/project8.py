import streamlit as st
from prompt_templates import project8_prompt
from utils import show_quality_score

st.title("📚 Domain Prompt Booklet Generator")

domain = st.text_input("Domain")

purpose = st.selectbox(
    "Purpose",
    [
        "Research",
        "Training",
        "Documentation",
        "Marketing",
        "Analysis"
    ]
)

num_prompts = st.slider(
    "Number of Prompts",
    5,
    20,
    10
)

difficulty = st.selectbox(
    "Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Expert"
    ]
)

audience = st.selectbox(
    "Target Audience",
    [
        "Students",
        "Professionals",
        "Managers",
        "Researchers"
    ]
)

include_examples = st.checkbox(
    "Include Examples",
    value=True
)

include_variables = st.checkbox(
    "Include Variables",
    value=True
)

if st.button("🚀 Generate Prompt"):

    prompt = project8_prompt(
        domain,
        purpose,
        num_prompts,
        difficulty,
        audience,
        include_examples,
        include_variables
    )

    st.text_area(
        "Generated Prompt",
        prompt,
        height=350
    )

    show_quality_score(prompt)

    st.download_button(
        "⬇ Download Prompt",
        prompt,
        file_name="project8_prompt.txt"
    )

    st.subheader("Recommended AI Tools")

    st.info(
        "ChatGPT | Claude | Gemini"
    )

    st.subheader("Sample AI Output")

    st.success(
        f"""
Example Output:

1. {domain} Risk Analysis Prompt

2. {domain} Customer Support Prompt

3. {domain} Market Research Prompt

4. {domain} Documentation Prompt

5. {domain} Forecasting Prompt
"""
    )