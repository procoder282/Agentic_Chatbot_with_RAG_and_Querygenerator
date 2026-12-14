import streamlit as st
from langchain_groq import ChatGroq
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

st.title("Query Generator Application")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("all_db/emp_db.csv")

columns = df.columns.tolist()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

question = st.text_input("Enter your question here:")

prompt = '''
Role:
Act as a professional reasoning and coding expert in Python, Pandas, and Excel.

Task:
Generate executable Python code to filter the existing DataFrame df.

Inputs:
1. User question: {}
2. Database schema: {}

Constraints:
1. Use only the provided column names.
2. Handle multiple conditions, comparisons, text matching, and missing values.
3. Store filtered records in a variable named result.
4. Output only executable Python code without explanations or Markdown.
5. Do not invent columns, values, or conditions.
6. The output should run when passed to exec().

Generate code for the given user question and schema.
'''.format(question, columns)

if st.button("Generate Answer"):
    if question.strip():
        response = llm.invoke(prompt)
        code = response.content.strip()

        if code.startswith("```"):
            code = code.split("\n", 1)[1]
            if code.endswith("```"):
                code = code[:-3].strip()

        namespace = {"df": df}
        exec(code, namespace)

        st.write("Answer is:")
        st.write(namespace["result"])
    else:
        st.warning("Please enter a question.")
