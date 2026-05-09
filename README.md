# AI Resume Tailoring Assistant

## Overview

AI Resume Tailoring Assistant is a focused GenAI workflow tool designed to help job seekers customize resumes for specific job descriptions.

The tool analyzes a resume against a target job posting, extracts ATS keywords, rewrites resume bullet points, and identifies potentially hallucinated skills or inferred experience.

This project focuses on improving a narrow business workflow rather than building a general-purpose chatbot.

---

# Context, User, and Problem

Many job seekers repeatedly edit resumes for different applications. This process is time-consuming and inconsistent, especially when trying to align with ATS systems and job-specific keywords.

The target users are:
- students
- entry-level applicants
- job seekers applying to multiple analyst or consulting roles

The workflow improved by this tool:
1. Paste resume
2. Paste job description
3. Generate tailored resume suggestions
4. Review hallucination warnings before submitting applications

---

# Solution and Design

The application was built using:
- Python
- Streamlit
- Google Gemini API

Core features:
- Match analysis
- ATS keyword extraction
- Resume bullet rewriting
- Hallucination detection

The application intentionally avoids unnecessary complexity such as:
- multi-agent systems
- RAG pipelines
- web scraping
- automatic job applications

The goal is to keep the workflow focused and reliable.

---

# Evaluation and Results

## Baseline

Baseline comparison:
- manually rewriting resumes
- generic prompt-only ChatGPT usage

Example generic baseline prompt:
"Improve my resume for this job."

## Test Cases

The tool was tested using:
1. Data Analyst job description
2. Financial Analyst job description
3. Consulting Analyst job description

## Evaluation Criteria

The outputs were evaluated based on:
- relevance to the job description
- ATS keyword alignment
- clarity of rewritten bullet points
- hallucinated or unsupported skills

## Findings

The tool improved:
- keyword alignment
- resume specificity
- consistency across applications

However, the model sometimes inferred:
- dashboarding experience
- cross-functional collaboration
- stakeholder management

even when these skills were not explicitly stated in the original resume.

This demonstrates why human review remains necessary.

---

# Artifact Snapshot

Example outputs include:
- Match Analysis
- ATS Keywords
- Tailored Resume Suggestions
- Hallucination Warnings

The Streamlit interface allows users to quickly test resumes against job descriptions using either custom input or sample data.

## Application Interface

### Home Page

![Home Page](screenshots/screenshot_home.png)

---

### Sample Input

![Sample Input](screenshots/screenshot_sample_input.png)

---

### Generated Results

![Results 1](screenshots/screenshot_results_1.png)

![Results 2](screenshots/screenshot_results_2.png)
---

# Setup Instructions

## Install dependencies

```bash
pip install -r requirements.txt