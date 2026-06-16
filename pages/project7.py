import streamlit as st

st.title("📝 AI Blog / Presentation Prompt Generator")

st.markdown(
    "Generate professional prompts for blogs and presentations."
)

# -----------------------------
# Input Section
# -----------------------------

st.subheader("Input Details")

topic = st.text_input("Topic")

audience = st.selectbox(
    "Audience",
    [
        "Students",
        "Professionals",
        "Researchers",
        "Managers",
        "General Public"
    ]
)

format_type = st.selectbox(
    "Format",
    [
        "Blog",
        "Presentation"
    ]
)

tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Academic",
        "Creative",
        "Conversational"
    ]
)

length = st.selectbox(
    "Length",
    [
        "Short",
        "Medium",
        "Long"
    ]
)

language = st.selectbox(
    "Language",
    [
        "English",
        "Hindi",
        "Telugu"
    ]
)

keywords = st.text_input(
    "Keywords (comma separated)"
)

visual_style = st.selectbox(
    "Visual Style",
    [
        "Corporate",
        "Modern",
        "Minimal",
        "Educational"
    ]
)

# -----------------------------
# Generate Prompt
# -----------------------------

if st.button("🚀 Generate Prompt"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:

        prompt = f"""
Act as an expert content creator.

Create a {format_type} on the topic:

"{topic}"

Target Audience:
{audience}

Tone:
{tone}

Length:
{length}

Language:
{language}

Keywords:
{keywords}

Visual Style:
{visual_style}

Requirements:

1. Use clear structure.
2. Provide engaging content.
3. Include practical examples.
4. Tailor content to the audience.
5. Ensure professional quality.

If presentation:
- Create slide-wise content
- Suggest visuals for each slide

If blog:
- Include headings and subheadings
- Add conclusion and key takeaways
"""

        st.success("Prompt Generated Successfully")

        st.text_area(
            "Generated Prompt",
            prompt,
            height=350
        )

        st.download_button(
            "⬇ Download Prompt",
            prompt,
            file_name="project7_prompt.txt"
        )

        st.subheader("⭐ Recommended AI Tools")

        if format_type == "Blog":
            st.info("ChatGPT | Claude | Gemini")
        else:
            st.info("Gamma | Canva AI | ChatGPT")