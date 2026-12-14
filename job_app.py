import os

import streamlit as st
from fpdf import FPDF
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1,
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI-Powered Interview Preparation App")

job_role = st.text_input("Enter your job role:")
experience_level = st.text_input("Enter your experience level:")
difficulty_level = st.text_input("Enter the difficulty level:")
technical_topics = st.text_input("Enter the technical topics:")



prompt = '''Act like a professional interviewer and create a comprehensive interview preparation guide 
for the specified job role, experience level, difficulty level, and technical topics.
Provide a structured outline with 5 common interview questions, and best expected answers.
add 1 expected follow up question for each of the 5 questions.
Include real-life examples and practical tips to help candidates excel in their interviews.

Job Role: {}
Experience Level: {}
Difficulty Level: {}
Technical Topics: {}'''.format(job_role, experience_level, difficulty_level, technical_topics)

if st.button("Generate Interview Preparation Guide"):
    response = llm.invoke(prompt)
    notes = response.content

    # Display notes
    st.markdown(notes)

    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Helvetica", size=12)

    # Add title
    pdf.set_font("Helvetica", style="B", size=16)
    pdf.cell(0, 10, text="AI-Powered Notes", new_x="LMARGIN",
             new_y="NEXT", align="C")

    pdf.ln(5)

    # Add generated notes
    pdf.set_font("Helvetica", size=11)

    # Replace unsupported Unicode characters if necessary
    notes = notes.encode("latin-1", "replace").decode("latin-1")

    pdf.multi_cell(0, 7, text=notes)

    # Generate PDF as bytes
    pdf_bytes = bytes(pdf.output())

    # Download button
    st.download_button(
        label="Download Notes as PDF",
        data=pdf_bytes,
        file_name="generated_notes.pdf",
        mime="application/pdf"
    )
