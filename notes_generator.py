import streamlit as st
from fpdf import FPDF
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1,
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI-Powered Notes Generator App")

year = st.text_input("Enter your year:")
branch = st.text_input("Enter your branch:")
topic = st.text_input("Enter your topic:")
subjects = st.text_input("Enter your subjects:")

prompt = '''Act like a professional educator and create concise,explain topic with real-life analogies,
properly formatted notes like articles from Medium for student-specific content.
Add tables and lists wherever appropriate, including subtopics.give notes in exam format like a topper.

Topic: {}
Year: {}
Branch: {}
Subjects: {}'''.format(topic, year, branch, subjects)

if st.button("Generate Notes"):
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
