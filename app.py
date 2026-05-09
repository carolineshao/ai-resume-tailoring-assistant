import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

from prompts import TAILOR_PROMPT
from sample_data import SAMPLE_RESUME, SAMPLE_JD
from evaluator import check_hallucinated_skills

# Load environment variables
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-flash-latest")

# Page config
st.set_page_config(
    page_title="AI Resume Tailoring Assistant",
    page_icon="📄",
    layout="wide"
)

# Sidebar
st.sidebar.title("About")

st.sidebar.info(
    """
This tool helps job seekers tailor resumes to specific job descriptions.

Features:
- Match analysis
- ATS keyword extraction
- Resume bullet rewriting
- Hallucination warnings
"""
)
if st.sidebar.button("Load Sample Data"):
    st.session_state.resume = SAMPLE_RESUME
    st.session_state.jd = SAMPLE_JD


# Main title
st.title("📄 AI Resume Tailoring Assistant")

st.write(
    "Paste your resume and a job description below to generate tailored resume suggestions."
)

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    resume = st.text_area(
        "Resume",
        value=st.session_state.get("resume", ""),
        height=400,
        placeholder="Paste your resume here..."
    )

with col2:
    job_description = st.text_area(
        "Job Description",
        value=st.session_state.get("jd", ""),
        height=400,
        placeholder="Paste the job description here..."
    )

# Generate button
if st.button("Generate Tailored Resume"):

    if resume and job_description:

        with st.spinner("Analyzing resume and generating suggestions..."):

            prompt = TAILOR_PROMPT.format(
                resume=resume,
                job_description=job_description
            )

            response = model.generate_content(prompt)

        st.success("Analysis complete!")

        st.markdown("---")

        st.markdown(response.text)
        warnings = check_hallucinated_skills(resume, response.text)

        if warnings:
            st.warning(
        "Potential hallucinated or inferred skills found: "
        + ", ".join(warnings)
        + ". Please review before using."
        )
        else:
            st.success("No obvious unsupported skills detected.")

    else:
        st.warning("Please fill in both fields.")