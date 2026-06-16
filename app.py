import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Prompt Generator Suite",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom Styling
# -----------------------------
st.markdown("""
<style>

.main-title {
    font-size: 48px;
    font-weight: bold;
    text-align: center;
    color: #4CAF50;
    margin-bottom: 10px;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: #9E9E9E;
    margin-bottom: 25px;
}

.footer {
    text-align: center;
    color: gray;
    padding-top: 20px;
}

.metric-card {
    border-radius: 12px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 Navigation")

st.sidebar.markdown("---")

st.sidebar.info(
    """
### AI Prompt Generator Suite

**Projects Included**

✅ Project 7 – Blog / Presentation Generator

✅ Project 8 – Domain Prompt Booklet Generator

✅ Project 9 – Agentic AI Simulator

✅ Project 10 – Hallucination Audit Generator

---

**XYZon AI Internship**

Module 3 Projects (7–10)
"""
)

page = st.sidebar.radio(
    "Select Project",
    [
        "🏠 Home",
        "📝 Project 7",
        "📚 Project 8",
        "🤖 Project 9",
        "🔍 Project 10"
    ]
)

# -----------------------------
# Home Page
# -----------------------------
if page == "🏠 Home":

    st.markdown(
        "<div class='main-title'>🤖 AI Prompt Generator Suite</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='sub-title'>XYZon AI Internship - Module 3 Projects (7–10)</div>",
        unsafe_allow_html=True
    )

    st.write("")

    # -----------------------------
    # Project Statistics
    # -----------------------------
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Projects", "4")

    with col2:
        st.metric("Prompt Types", "20+")

    with col3:
        st.metric("AI Tools", "6+")

    with col4:
        st.metric("Status", "Completed")

    st.divider()

    # -----------------------------
    # Project Cards
    # -----------------------------
    st.subheader("📂 Included Projects")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            """
📝 **Project 7**

AI Blog / Presentation Prompt Generator
"""
        )

        st.info(
            """
📚 **Project 8**

Domain Prompt Booklet Generator
"""
        )

    with col2:
        st.info(
            """
🤖 **Project 9**

Agentic AI Conversation Simulator
"""
        )

        st.info(
            """
🔍 **Project 10**

Hallucination Audit Prompt Generator
"""
        )

    st.divider()

    # -----------------------------
    # Features
    # -----------------------------
    st.subheader("🚀 Key Features")

    st.write("""
✔ Dynamic Prompt Generation

✔ Prompt Quality Scoring

✔ Download Prompt Functionality

✔ Professional Prompt Templates

✔ Recommended AI Tool Suggestions

✔ Sample AI Output Preview

✔ User-Friendly Interface

✔ Internship Demonstration Ready
""")

    st.divider()

    # -----------------------------
    # About Section
    # -----------------------------
    st.subheader("ℹ️ About")

    st.write("""
This application was developed as part of the **XYZon AI Internship**.

The suite contains four specialized prompt generators:

- Blog & Presentation Generation
- Domain Prompt Booklet Creation
- Agentic AI Simulation
- Hallucination Auditing

The objective is to help users generate high-quality prompts that can be directly used with modern AI tools such as ChatGPT, Claude, Gemini, Perplexity, Gamma, and Canva AI.
""")

    st.divider()

    # -----------------------------
    # Technologies Used
    # -----------------------------
    st.subheader("🛠️ Technologies Used")

    st.write("""
- Python
- Streamlit
- Prompt Engineering
- Generative AI Concepts
- Responsible AI Principles
""")

    st.divider()

    # -----------------------------
    # Footer
    # -----------------------------
    st.caption(
        "Developed by Ravi Chandrika Y | XYZon AI Internship | Module 3 Projects (7–10)"
    )

# -----------------------------
# Project 7
# -----------------------------
elif page == "📝 Project 7":
    with open("pages/project7.py", encoding="utf-8") as f:
        exec(f.read())

# -----------------------------
# Project 8
# -----------------------------
elif page == "📚 Project 8":
    with open("pages/project8.py", encoding="utf-8") as f:
        exec(f.read())

# -----------------------------
# Project 9
# -----------------------------
elif page == "🤖 Project 9":
    with open("pages/project9.py", encoding="utf-8") as f:
        exec(f.read())

# -----------------------------
# Project 10
# -----------------------------
elif page == "🔍 Project 10":
    with open("pages/project10.py", encoding="utf-8") as f:
        exec(f.read())