from langchain_groq import ChatGroq
from dotenv import load_dotenv
import pandas as pd
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


def file_decision(question, filename1, filename2, filename3):
    df1 = pd.read_csv(filename1)
    df2 = pd.read_csv(filename2)
    df3 = pd.read_csv(filename3)

    columns1 = df1.columns.tolist()
    columns2 = df2.columns.tolist()
    columns3 = df3.columns.tolist()

    prompt = f"""
Act as a data classification expert.

You have three CSV files with these columns:

File 1: {filename1}
Columns: {columns1}

File 2: {filename2}
Columns: {columns2}

File 3: {filename3}
Columns: {columns3}

User question: {question}

Choose the single most relevant file based on its column names.

Return ONLY the exact filename from these options:
{filename1}
{filename2}
{filename3}

Do not include explanations, quotes, or Markdown.
just return one of the file name either : emp_db.csv , emp_projects.csv , emp_leaves.csv
"""

    response = llm.invoke(prompt)
    final_file = response.content.strip().strip("'\"")

    # Validate the selected filename
    valid_files = [filename1, filename2, filename3]

    

    return final_file

def query_csv(question, final_file):
    df = pd.read_csv(final_file)
    columns = df.columns.tolist()

    prompt = f"""
Role:
Act as a professional Python and Pandas expert.

Task:
Generate Python code to filter the existing DataFrame df.

User question: {question}
Database schema: {columns}

Constraints:
1. Use only the provided column names.
2. Handle multiple conditions, comparisons, text matching,
   and missing values when required.
3. Store the filtered records in a variable named result.
4. Output only executable Python code without explanations
   or Markdown.
5. Do not invent columns, values, or conditions.
6. Do not modify the original DataFrame.
7. give answer as plain text readable form and just return relevant column names as asked 
8.do not return full column names in the answer just add data
9. if you dont have enough info say "I am unable to answer this"

Generate the code now.
"""

    response = llm.invoke(prompt)
    code = response.content.strip()

    # Remove Markdown code fences
    if code.startswith("```"):
        code = code.split("\n", 1)[1]

        if code.endswith("```"):
            code = code[:-3].strip()

    namespace = {"df": df, "pd": pd}
    exec(code, namespace)

    result = namespace["result"]

    if isinstance(result, (pd.DataFrame, pd.Series)):
        return result.to_string(index=False)

    return str(result)

def tool_select(question):

    prompt = '''
    act as a skilled classification expert 
    I will provide you with a question and you have to tell me which tool i must use to 
    answer the given question.
    available tool options are:
    1. Query generator 2.RAG pipeline
    Use RAG pipeline only when we need to look inside text files or pdf files
    Use Query generator when we must inspect some tabular,csv form of data
    Strictly give answer as either 'query_generator' or 'rag_tool' only
    also redirect to query generator whenever a company related data is in question
    the rag_pipeline just has information about a book: ArtOfWar.pdf which is related totheory and practice of warfare-the principles of strategy, stratagem, and the proper use of strength, weakness, and energy in military conflict.
    question: {}
'''.format(question)

    ans = llm.invoke(prompt)
    return ans.content

def rag_pipeline(file_path,question):
    reader = PdfReader(file_path)
    all_text = ""
    for page in reader.pages:
        all_text += page.extract_text()
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,  # Maximum length of each chunk
    chunk_overlap=300,  # Number of characters to overlap between chunks
    )

    chunks =splitter.split_text(all_text)
    import chromadb
    client = chromadb.Client()
    vectordb = client.get_or_create_collection("rag_collection")
    vectordb.add(
    documents=chunks,
    ids =['c'+str(i) for i in range(len(chunks))]) ## creates a unique id for each chunk
    result = vectordb.query(
    query_texts=[question],
    n_results=3  ##most similar chunks to return
    )
    selected_chunks = result['documents'][0] ## returns the list of n most similar chunks to the query

    prompt = '''
    You are a helpful assistant that answers questions only based on the context provided. 
    Use the context to answer the question as best as you can.
    Give output in plain text format and stay concise and to the point.
    Use the chunks provided in the context to answer the question.
    given inputs :
    relevant_chunks : {}
    question : {}
    If the context does not contain any/enough information, say "I don't have enough context to answer this question.".'''.format(selected_chunks, question)
    response = llm.invoke(prompt)

    return response.content