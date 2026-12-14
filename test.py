from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

def tool_select(question):

    prompt = '''
    act as a skilled classification expert 
    I will provide you with a question and you have to tell me which tool i must use to 
    answer the given question.
    available tool options are:
    1. Query generator 2.RAG pipeline
    Use RAG pipeline only when we need to look inside text files or pdf files
    Use Query generator when we must inspect some tabular,csv form of data
    Strictly give answer as either 'query_generator' or 'rag_pipeline' only
    question: {}
'''.format(question)

    ans = llm.invoke(prompt)
    return ans.content


res = tool_select("how may employees are present today?")
print(res)