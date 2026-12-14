from langchain_groq import ChatGroq
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv


load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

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
    
    
       

