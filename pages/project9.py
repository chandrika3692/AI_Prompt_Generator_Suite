import streamlit as st
from prompt_templates import project9_prompt
from utils import show_quality_score

st.title("🤖 Agentic AI Conversation Simulator")

scenario = st.text_input("Scenario")

goal = st.text_input("Goal")

agent_role = st.selectbox(
    "Agent Role",
    [
        "Project Manager",
        "Research Analyst",
        "Data Scientist",
        "Marketing Strategist",
        "Cybersecurity Analyst"
    ]
)

thinking_style = st.selectbox(
    "Thinking Style",
    [
        "Step-by-Step",
        "Chain of Thought",
        "Decision Tree"
    ]
)

tools = st.multiselect(
    "Available Tools",
    [
        "Web Search",
        "Calculator",
        "Spreadsheet",
        "Database",
        "Knowledge Base"
    ]
)

constraints = st.text_area(
    "Constraints"
)

if st.button("🚀 Generate Prompt"):

    prompt = project9_prompt(
        scenario,
        goal,
        agent_role,
        thinking_style,
        tools,
        constraints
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
        file_name="project9_prompt.txt"
    )

    st.subheader("Recommended AI Tools")

    st.info(
        "ChatGPT | Claude | Gemini"
    )

    st.subheader("Sample Agent Output")

    st.success(
        f"""
Goal Analysis:
The agent first understands the objective.

Planning:
Creates a detailed execution strategy.

Execution:
Performs each step systematically.

Review:
Evaluates results and improves output.

Final Recommendation:
Provides optimized solution.
"""
    )