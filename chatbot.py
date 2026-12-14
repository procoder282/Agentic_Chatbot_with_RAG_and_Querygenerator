import streamlit as st
from tool import *
##from langchain_groq import ChatGroq
##from dotenv import load_dotenv
##load_dotenv()

##llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)


if 'messages' not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['message'])

question = st.chat_input("Ask a question")
if question:
    st.session_state.messages.append({'role':'user','message':question})
    with st.chat_message('user'):
        st.markdown(question)
    decision = tool_select(question)

    if decision=="query_generator":
        answer = file_decision(question,"all_db/emp_db.csv","all_db/emp_projects.csv","all_db/emp_leaves.csv")
    else:
        answer = rag_pipeline("ArtOfWar.pdf",question)

    if answer:
        st.session_state.messages.append({'role':'assistant','message':answer})
        with st.chat_message('assistant'):
            st.markdown(answer) ## if not written then it waits for 'for-loop' to load it after page refreshes

    
    