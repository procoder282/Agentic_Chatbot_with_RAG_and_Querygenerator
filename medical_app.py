##first pip install on anaconda prompt
import streamlit as st
from sympy import python
## same as previous code 
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()
llm = ChatGroq(model='openai/gpt-oss-120b', temperature=1, api_key=os.getenv("GROQ_API_KEY"))
##page title
st.title("AI-Powered Medical Assistance App")

##text input gets user input for symptoms
symptoms = st.text_input("Enter your symptoms:")


prompt = '''
Act like a professional medical assistant with years of experience and give me a treatment
plan with medicine names & 4-5 simple, easily available and effective home remedies
with a short description for each symptom.

The constraints are that patients may have some allergies or be underage,
so please provide the treatment plan in a numbered list format mapped
with the symptoms and allergies, with appropriate dosages.

For context, assume that the patient has some common allergies like
pollen, dust, and certain foods. So suggest remedies that are safe
for patients with these allergies.

The output should be in a well-written and clear numbered list format
mapped with the symptoms and allergies.

Do not give extra unnecessary information for the following symptoms:
symptoms: {}".format(symptoms)'''




## if user presses the button, call the llm.invoke() method with the prompt and display the response on screen using st.write()
if st.button("Get Treatment Plan"):
    response = llm.invoke(prompt)
    st.write(response.content)


##financial advisor - 
"""prompt = '''
Act like a professional financial advisor with years of experience and
provide a financial plan with investment options and 4-5 simple,
easily accessible and effective money-saving strategies, with a short
description for each financial goal.

The constraints are that users may have different income levels,
financial obligations, risk tolerances, and investment experience,
so provide the financial plan in a numbered list format mapped to
their financial goals and financial circumstances, with appropriate
calculations and risk considerations.

For context, assume that the user may have common financial concerns
such as limited savings, existing debts, and uncertain income.
Suggest suitable financial strategies based on these constraints.

The output should be in a well-written and clear numbered list format
mapped to the user's financial goals.

Do not give extra unnecessary information for the following query:
symptoms: {}".format(symptoms)'''

## Teaching assistant - act like a professional teaching assistant with years of experience
#  and give me a lesson plan with teaching strategies, learning activities, and assessment methods for the following subject: subject:{}'''.format(subject)
"""


"""
i will provide you with an example of resume input and required output format.
you are expected to generate a similar output for next input.

ex 1 : resume input :
"Name: Sachin Kumar
3+ years of experience in AI development  in EY technologies , skilled in LLM finetuning."

ex 1 : required output format : 
{"name": "Sachin Kumar", "experience": "3+ years",
"skills": ["AI development", "LLM finetuning"], 
"designation": "AI engineer", "company": "EY technologies"}

ex 2 : resume input :
"Name: Priya Sharma
5+ years of experience in data science and machine learning at Google, proficient in Python and R."

ex 2 : required output format :
{"name": "Priya Sharma", "experience": "5+ years",
"skills": ["data science", "machine learning", "Python", "R"], 
"designation": "Data Scientist", "company": "Google"}

ex 3 : resume input :
"Name: Rahul Verma  
3+ years of experience in software engineering at Microsoft, skilled in Java and JavaScript."

give me the output in the same format for the above input of ex 3.
"""