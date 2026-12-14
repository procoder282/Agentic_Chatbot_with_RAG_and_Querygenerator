# Agentic Chatbot with RAG and Query Generator

An AI-powered, multi-functional chatbot system built using **Python, Streamlit, LangChain, Groq LLMs, Retrieval-Augmented Generation (RAG), Pandas, ChromaDB, and LangGraph**.

The project combines document-based question answering, natural-language data querying, AI-powered applications, and a WhatsApp chatbot integration into one repository.

Instead of using a single approach for every question, the main chatbot identifies the type of information requested and routes the query to the appropriate processing pipeline.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Objectives](#2-objectives)
3. [Key Features](#3-key-features)
4. [System Architecture](#4-system-architecture)
5. [Project Modules](#5-project-modules)
6. [RAG Pipeline](#6-rag-pipeline)
7. [Natural Language to SQL-Style Data Querying](#7-natural-language-to-sql-style-data-querying)
8. [Dataset Description](#8-dataset-description)
9. [Technology Stack](#9-technology-stack)
10. [Project Structure](#10-project-structure)
11. [Installation and Setup](#11-installation-and-setup)
12. [Environment Configuration](#12-environment-configuration)
13. [Running the Applications](#13-running-the-applications)
14. [Testing](#14-testing)
15. [Example Use Cases](#15-example-use-cases)
16. [Security Considerations](#16-security-considerations)
17. [Limitations and Future Improvements](#17-limitations-and-future-improvements)
18. [Learning Outcomes](#18-learning-outcomes)
19. [Contributing](#19-contributing)
20. [License](#20-license)

---

## 1. Project Overview

The **Agentic Chatbot with RAG and Query Generator** is a collection of AI-powered applications designed to handle different categories of user queries through specialized processing workflows.

Traditional chatbots generally depend on a single language model to generate responses. However, different questions require different information retrieval techniques.

For example:

- A question about employee information requires searching structured CSV data.
- A question about a PDF document requires retrieving relevant document content.
- A question about interview preparation requires generating customized content.
- A student requesting study material requires structured educational notes.

This project addresses these requirements by combining multiple AI-powered components.

The central chatbot uses an LLM-based tool-selection mechanism to determine whether a question should be handled by:

- **Query Generator:** For structured and tabular information stored in CSV files.
- **RAG Pipeline:** For unstructured information contained in PDF documents.

The repository also contains independent Streamlit applications for interview preparation, medical assistance, and educational notes generation, along with a Flask-based WhatsApp chatbot integration.

### Repository

GitHub: https://github.com/procoder282/Agentic_Chatbot_with_RAG_and_Querygenerator

---

## 2. Objectives

The primary objectives of this project are:

1. **Intelligent Query Routing:** Identify the type of user query and select the most suitable processing tool.

2. **Document-Based Question Answering:** Retrieve relevant information from PDF documents and generate context-aware responses using RAG.

3. **Natural Language Data Querying:** Allow users to retrieve information from CSV datasets using ordinary English questions instead of manually writing Pandas queries.

4. **AI-Powered Content Generation:** Generate customized interview preparation material and educational notes.

5. **Conversational Interaction:** Provide an interactive chatbot interface with conversation history.

6. **Multi-Agent Integration:** Explore agent-based workflows through LangGraph and notebook-based implementations.

7. **Messaging Platform Integration:** Extend chatbot interaction through a Flask webhook connected to Twilio WhatsApp messaging.

---

## 3. Key Features

### 3.1 Intelligent Tool Selection

The chatbot uses an LLM-based classification mechanism to identify the appropriate tool for a given question.

- Structured data questions are directed to the Query Generator.
- PDF and document-related questions are directed to the RAG Pipeline.
- The system uses the selected tool to generate the response.

### 3.2 Retrieval-Augmented Generation (RAG)

- Reads PDF documents.
- Extracts text from individual pages.
- Splits extracted text into smaller overlapping chunks.
- Stores document chunks in a ChromaDB vector collection.
- Retrieves the most relevant chunks for a user question.
- Generates responses using the retrieved context.

### 3.3 Natural Language Query Generation

- Supports CSV file-based data retrieval.
- Identifies relevant datasets based on their column names.
- Generates executable Pandas code from natural-language questions.
- Filters records using conditions and comparisons.
- Displays the resulting information in a readable format.

### 3.4 AI-Powered Applications

The repository includes three independent Streamlit applications:

- AI-Powered Interview Preparation App
- AI-Powered Medical Assistance App
- AI-Powered Notes Generator App

### 3.5 WhatsApp Chatbot Integration

- Uses Flask to expose a webhook endpoint.
- Receives incoming WhatsApp messages through Twilio.
- Passes incoming questions to the LangGraph agent.
- Returns generated responses through Twilio MessagingResponse.

---

## 4. System Architecture

The main chatbot follows a tool-routing architecture.

### Overall Workflow

```text
                 USER
                   |
                   v
          Streamlit Chat Interface
                   |
                   v
             User Question
                   |
                   v
          LLM-Based Tool Selection
                   |
          +--------+--------+
          |                 |
          v                 v
    Query Generator      RAG Pipeline
          |                 |
          v                 v
    CSV Datasets        PDF Document
          |                 |
          v                 v
    Pandas Filtering    Text Extraction
          |                 |
          |                 v
          |             Text Chunking
          |                 |
          |                 v
          |              ChromaDB
          |                 |
          |                 v
          |           Relevant Retrieval
          |                 |
          +--------+--------+
                   |
                   v
             Groq LLM
                   |
                   v
             Final Answer
                   |
                   v
            Streamlit UI
```

### Architecture Explanation

**Step 1 – User Input:** The user enters a question through the Streamlit chatbot interface.

**Step 2 – Tool Selection:** The LLM analyzes the question and determines which processing pipeline is appropriate.

**Step 3 – Query Processing:**

- For structured data, the system identifies the relevant CSV file and generates Pandas filtering code.
- For unstructured data, the RAG pipeline retrieves relevant information from the PDF document.

**Step 4 – Response Generation:** The selected pipeline uses the Groq language model to produce a response.

**Step 5 – Output:** The generated answer is displayed in the Streamlit chat interface.

---

## 5. Project Modules

### 5.1 Main Chatbot – `chatbot.py`

This is the central application that connects the Query Generator and RAG Pipeline.

**Responsibilities:**

- Provides an interactive Streamlit chat interface.
- Maintains conversation history using Streamlit session state.
- Accepts user questions.
- Calls the `tool_select()` function to identify the appropriate processing pipeline.
- Routes structured-data questions to the Query Generator.
- Routes document-related questions to the RAG Pipeline.
- Displays the generated response.

**Main workflow:**

```text
User Question
     |
     v
tool_select()
     |
     v
Identify Required Tool
     |
     +------------------+
     |                  |
     v                  v
Query Generator      RAG Pipeline
     |                  |
     +--------+---------+
              |
              v
         Final Answer
```

### 5.2 Tool Selection and Query Processing – `tool.py`

This module contains the main functions responsible for intelligent query routing and data processing.

**Important functions:**

**`tool_select(question)`**

- Accepts the user's question.
- Uses the LLM to classify the question.
- Determines whether the Query Generator or RAG Pipeline should process it.

**`file_decision(question, filename1, filename2, filename3)`**

- Reads the available CSV files.
- Extracts their column names.
- Sends the question and dataset schemas to the LLM.
- Selects the most relevant CSV file.

**`query_csv(question, final_file)`**

- Loads the selected CSV dataset.
- Extracts the available column names.
- Generates Pandas code based on the question.
- Executes the generated code.
- Returns the filtered result in a readable format.

This module acts as the core processing component for the main chatbot.

### 5.3 RAG Implementation – `rag_tool.py`

This module implements the Retrieval-Augmented Generation pipeline.

**Responsibilities:**

- Reads PDF documents using PyPDF2.
- Extracts text from document pages.
- Splits the extracted text using `RecursiveCharacterTextSplitter`.
- Uses a chunk size of 2000 characters and an overlap of 300 characters.
- Stores chunks in a ChromaDB collection.
- Retrieves the three most relevant chunks for a question.
- Passes the retrieved context to the Groq LLM.
- Generates an answer based on the available document content.

**Main function:**

`rag_pipeline(file_path, question)`

**Output:** A context-based answer generated from the retrieved document content.

### 5.4 Query Generator Application – `query_app.py`

A standalone Streamlit application that allows users to query CSV datasets using natural language.

**Features:**

- Upload a CSV file through the Streamlit interface.
- Uses `emp_db.csv` as the default dataset when no file is uploaded.
- Extracts the available DataFrame column names.
- Generates Pandas filtering code using the Groq LLM.
- Supports multiple conditions, comparisons, text matching, and missing-value handling through generated code.
- Displays the filtered result.

**Example:**

User question:

```text
Show all employees belonging to the IT department.
```

The application uses the dataset schema to generate the corresponding Pandas filtering logic and displays the matching records.

### 5.5 AI-Powered Interview Preparation – `job_app.py`

A Streamlit application that generates customized interview preparation material.

**User inputs:**

- Job role
- Experience level
- Difficulty level
- Technical topics

**Generated output:**

- Five common interview questions.
- Expected answers for each question.
- One follow-up question for each main question.
- Real-life examples.
- Practical interview preparation tips.

The generated content is displayed in the application and can also be downloaded as a PDF.

### 5.6 AI-Powered Medical Assistance – `medical_app.py`

A Streamlit application that accepts user-reported symptoms and generates an AI-based informational response.

**Features:**

- Accepts symptoms through a text input.
- Uses the Groq LLM to generate a structured response.
- Requests symptom-related treatment information.
- Includes medicine-related suggestions and home-remedy information.
- Attempts to account for common allergies and age-related considerations.

**Important:** This is an experimental AI-generated information feature, not a clinically validated medical system. Its output must not be treated as a diagnosis, prescription, or substitute for professional medical advice.

### 5.7 AI-Powered Notes Generator – `notes_generator.py`

A Streamlit application designed to generate customized educational notes.

**User inputs:**

- Academic year
- Branch
- Topic
- Subjects

**Generated output:**

- Topic explanations.
- Real-life analogies.
- Structured notes.
- Tables and lists where appropriate.
- Student-oriented educational content.

The generated notes are displayed in the application and can be downloaded as a PDF.

### 5.8 WhatsApp Chatbot – `whatsapp_bot.py`

This module integrates the multi-agent chatbot workflow with WhatsApp through Twilio and Flask.

**Technologies:**

- Flask
- Twilio
- LangGraph
- Python

**Working:**

1. Flask starts a web server on port `5000`.
2. The `/` endpoint provides a basic connectivity test.
3. The `/webhook` endpoint receives incoming WhatsApp messages.
4. The incoming message is extracted from the request.
5. The message is passed to the `langgraph_agent`.
6. The generated response is wrapped using Twilio's `MessagingResponse`.
7. The response is returned to Twilio.

The application therefore provides a messaging-based interface to the multi-agent workflow.

### 5.9 Test Files

**`test.py`**

A manual test script for checking the LLM-based tool-selection function.

It tests whether a question is classified as requiring the Query Generator or the RAG Pipeline.

**`test2.py`**

A manual test script that invokes `rag_pipeline()` with a PDF document and a sample question.

### 5.10 Jupyter Notebooks

The repository also contains notebooks for exploring individual AI concepts and implementations.

| Notebook | Purpose |
|---|---|
| `basic.ipynb` | Basic LLM and application experiments |
| `query_gen.ipynb` | Query-generation workflow experiments |
| `rag.ipynb` | Retrieval-Augmented Generation implementation and experiments |
| `muti_agent.ipynb` | Multi-agent workflow experiments |

These notebooks provide an experimental and development-oriented view of the concepts used in the project.

---

## 6. RAG Pipeline

Retrieval-Augmented Generation combines information retrieval with language-model-based response generation.

Instead of depending only on the LLM's pre-trained knowledge, the system retrieves relevant information from an external document and uses that information as context.

### RAG Workflow

**1. Document Loading**

The PDF document is loaded using `PdfReader` from PyPDF2.

**2. Text Extraction**

Text is extracted from the individual pages of the PDF.

**3. Text Chunking**

The extracted text is divided into smaller chunks using `RecursiveCharacterTextSplitter`.

Configuration:

| Parameter | Value |
|---|---:|
| Chunk size | 2000 characters |
| Chunk overlap | 300 characters |

Chunk overlap helps preserve context between neighboring text segments.

**4. Vector Database Storage**

The document chunks are added to a ChromaDB collection.

Each chunk receives a unique identifier.

**5. Similarity-Based Retrieval**

When the user enters a question, ChromaDB retrieves the three most relevant document chunks.

**6. Context-Based Generation**

The retrieved chunks and the user question are passed to the Groq LLM.

The prompt instructs the model to answer using the supplied context and indicate when sufficient information is unavailable.

**7. Final Response**

The generated answer is returned to the chatbot.

### Why RAG?

- Uses external documents as a knowledge source.
- Provides context-specific answers.
- Reduces dependence on the model's general knowledge.
- Allows document-based question answering without training a new language model.

---

## 7. Natural Language to SQL-Style Data Querying

The project also explores querying structured datasets through natural language.

Instead of manually writing database queries or Pandas filtering expressions, users can ask questions in ordinary English.

**Example question:**

```text
Find employees who are working on active projects.
```

### Workflow

1. Load the available CSV datasets.
2. Extract the column names from each dataset.
3. Pass the question and dataset schemas to the LLM.
4. Select the most relevant dataset.
5. Generate Pandas filtering code.
6. Execute the generated code against the selected DataFrame.
7. Convert the result into readable output.

**Important:** This implementation uses Pandas and generated Python code. It is not a direct SQL database query engine.

---

## 8. Dataset Description

The project contains three CSV files inside the `all_db/` directory.

| Dataset | Description |
|---|---|
| `emp_db.csv` | Employee-related information |
| `emp_projects.csv` | Employee project-related information |
| `emp_leaves.csv` | Employee leave-related information |

### Dataset Selection

The `file_decision()` function uses the available column names to identify which dataset is most relevant to a question.

For example:

- Questions about employee details can be directed to `emp_db.csv`.
- Questions about project assignments can be directed to `emp_projects.csv`.
- Questions about employee leaves can be directed to `emp_leaves.csv`.

The selection is based on the dataset schemas provided to the LLM.

---

## 9. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application interfaces |
| Groq API | Language model inference |
| `openai/gpt-oss-120b` | Language model used in the applications |
| LangChain | LLM integration |
| Pandas | CSV processing and data filtering |
| PyPDF2 | PDF text extraction |
| ChromaDB | Vector storage and similarity retrieval |
| LangChain Text Splitters | Document chunking |
| Flask | Web server and webhook handling |
| Twilio | WhatsApp messaging integration |
| LangGraph | Multi-agent workflow experimentation |
| FPDF | PDF generation |
| Jupyter Notebook | Experimentation and development |
| python-dotenv | Environment variable management |

---

## 10. Project Structure

```text
Agentic_Chatbot_with_RAG_and_Querygenerator/
│
├── all_db/
│   ├── emp_db.csv
│   ├── emp_projects.csv
│   └── emp_leaves.csv
│
├── .gitignore
│
├── chatbot.py
├── tool.py
├── rag_tool.py
│
├── query_app.py
├── job_app.py
├── medical_app.py
├── notes_generator.py
│
├── whatsapp_bot.py
│
├── test.py
├── test2.py
│
├── basic.ipynb
├── query_gen.ipynb
├── rag.ipynb
└── muti_agent.ipynb
```

**Note:** The PDF used by the main RAG chatbot is expected at the project root as `ArtOfWar.pdf`. It is not included in the public repository, so you must provide a PDF that you are authorized to use and update the path if necessary.

---

## 11. Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10 or later recommended.
- pip package manager.
- Git.
- A Groq API key.
- Internet connectivity for Groq API requests.

### Step 1: Clone the Repository

```bash
git clone https://github.com/procoder282/Agentic_Chatbot_with_RAG_and_Querygenerator.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Agentic_Chatbot_with_RAG_and_Querygenerator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### Step 4: Install Core Dependencies

```bash
pip install streamlit pandas langchain langchain-groq langchain-text-splitters python-dotenv PyPDF2 chromadb fpdf2
```

For the WhatsApp integration:

```bash
pip install flask twilio ipynb langgraph
```

For notebook experimentation, install Jupyter:

```bash
pip install notebook
```

Some notebook cells may require additional packages depending on the experiments they contain.

---

## 12. Environment Configuration

The project uses the Groq API for language-model inference.

For security, API keys must be stored in environment variables rather than directly inside Python source files.

### Step 1: Create a `.env` File

Create a file named `.env` in the root project directory.

### Step 2: Add Your Groq API Key

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own valid API key.

### Step 3: Load the Environment Variable

The Python applications use `python-dotenv`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
```

The key is then supplied to the Groq client where required. LangChain's Groq integration can also read the `GROQ_API_KEY` environment variable.

### Step 4: Protect Your API Key

Make sure `.env` is included in `.gitignore`.

**Never commit or publish:**

- `.env`
- API keys
- Access tokens
- Private credentials

---

## 13. Running the Applications

Each Streamlit application can be started independently.

### 13.1 Main Agentic Chatbot

```bash
streamlit run chatbot.py
```

This launches the main chatbot interface.

**Requirement:** Place an authorized PDF document at the expected path `ArtOfWar.pdf` in the project root before using the RAG functionality.

### 13.2 Query Generator Application

```bash
streamlit run query_app.py
```

Upload a CSV file or use the default employee dataset.

### 13.3 Interview Preparation Application

```bash
streamlit run job_app.py
```

Enter the job role, experience level, difficulty level, and technical topics to generate an interview guide.

### 13.4 Medical Assistance Application

```bash
streamlit run medical_app.py
```

Enter symptoms to generate AI-based informational content.

### 13.5 Notes Generator Application

```bash
streamlit run notes_generator.py
```

Enter academic details and a topic to generate customized notes.

### 13.6 WhatsApp Chatbot

Start the Flask application:

```bash
python whatsapp_bot.py
```

The application runs on port `5000`.

For WhatsApp integration, configure a publicly accessible webhook URL with Twilio that points to:

```text
https://YOUR_PUBLIC_URL/webhook
```

The webhook must accept POST requests.

A local development tunnel can be used to expose the Flask server for testing. Configure the corresponding Twilio WhatsApp webhook settings before sending messages.

**Additional setup requirement:** `whatsapp_bot.py` imports `langgraph_agent` through `ipynb.fs.full.multi_agent`. Ensure that the notebook module name matches the actual notebook filename (`muti_agent.ipynb` in this repository), and that the required notebook-import and LangGraph dependencies are installed.

---

## 14. Testing

The repository includes two manual test scripts.

### Test 1: Tool Selection

Run:

```bash
python test.py
```

This checks the tool-selection function with a sample question.

The expected classification is either:

- `query_generator`
- `rag_pipeline`

### Test 2: RAG Pipeline

Run:

```bash
python test2.py
```

This invokes the RAG pipeline with a sample question about the PDF document.

Make sure the required PDF is present at the path specified in the script.

### Manual Application Testing

The Streamlit applications can also be tested individually by:

1. Starting the application.
2. Providing valid user inputs.
3. Checking the generated output.
4. Testing PDF downloads where available.
5. Checking behavior with missing or invalid inputs.

**Note:** `test.py` and `test2.py` are manual scripts, not a comprehensive automated unit-test suite.

---

## 15. Example Use Cases

### Use Case 1: Employee Information Retrieval

**User question:**

```text
Show the details of employees working in the IT department.
```

**Processing:**

Query Generator → Employee CSV → Pandas Filtering → Result

### Use Case 2: Project Information Retrieval

**User question:**

```text
Which employees are assigned to active projects?
```

**Processing:**

Query Generator → Project CSV → Pandas Filtering → Result

### Use Case 3: Document-Based Question Answering

**User question:**

```text
What is the central theme of the uploaded book?
```

**Processing:**

RAG Pipeline → PDF Extraction → Chunking → ChromaDB Retrieval → LLM Response

### Use Case 4: Interview Preparation

**User input:**

```text
Job Role: Python Developer
Experience: Fresher
Difficulty: Intermediate
Topics: Python, OOP, SQL
```

**Output:** A customized interview preparation guide with questions, expected answers, follow-up questions, and practical tips.

### Use Case 5: Educational Notes

**User input:**

```text
Year: Third Year
Branch: Computer Engineering
Topic: Retrieval-Augmented Generation
Subjects: Artificial Intelligence
```

**Output:** Structured educational notes with explanations and real-life analogies.

### Use Case 6: WhatsApp Interaction

A user sends a message to the configured WhatsApp chatbot.

The message is received through Twilio, processed by the LangGraph agent, and returned as a WhatsApp response.

---

## 16. Security Considerations

Security is important when working with LLM APIs, uploaded documents, and generated code.

### API Key Management

- Store API keys in `.env`.
- Load secrets using `python-dotenv`.
- Keep `.env` excluded from Git.
- Rotate exposed API keys immediately.
- Never publish API credentials in notebooks, source files, or screenshots.

### Generated Code Execution

The Query Generator uses Python's `exec()` to execute LLM-generated Pandas code.

This approach is suitable only for controlled experimentation with trusted inputs.

Executing arbitrary model-generated code can create serious security risks, including unauthorized file access and unintended system operations.

A production implementation should replace unrestricted `exec()` with a restricted query-expression system or a properly isolated execution environment.

### Document Handling

- Use trusted PDF files.
- Validate uploaded files before processing.
- Avoid processing confidential documents without appropriate access controls.

### WhatsApp Integration

- Protect webhook endpoints.
- Verify incoming Twilio requests.
- Avoid exposing private tokens or credentials.
- Use secure deployment settings for production.

### Medical Output

The medical assistance module is experimental and must not be used for diagnosis, prescribing medicines, or emergency decisions.

---

## 17. Limitations and Future Improvements

### Current Limitations

1. **Document Dependency:** The RAG pipeline requires a PDF document to be available at the configured file path.

2. **Context Limitations:** The quality of generated answers depends on PDF text extraction and retrieval relevance.

3. **Temporary Vector Storage:** The current RAG implementation uses a ChromaDB client collection without a configured persistent storage directory.

4. **Generated Code Execution:** The Query Generator uses `exec()`, which is unsafe for untrusted generated code.

5. **LLM Dependency:** AI-powered applications require a working Groq API connection.

6. **Notebook Integration:** The WhatsApp bot's notebook import must match the actual notebook module name.

7. **Medical Reliability:** Medical responses are LLM-generated and are not clinically validated.

8. **Testing Coverage:** The repository includes basic manual test scripts rather than a complete automated testing framework.

### Future Improvements

- Introduce a safer structured query execution engine.
- Add persistent vector database storage.
- Support multiple PDF documents.
- Implement document upload and indexing through the interface.
- Add source references and page-level citations to RAG responses.
- Improve query classification using structured routing and validation.
- Add automated testing using Pytest.
- Implement proper error handling and logging.
- Add authentication and user-level access control.
- Verify Twilio webhook signatures.
- Improve the multi-agent workflow with clearly defined agent responsibilities.
- Add deployment support using Docker and cloud hosting.
- Introduce conversation persistence across sessions.

---

## 18. Learning Outcomes

This project provides practical experience with:

- Building LLM-powered applications using LangChain.
- Integrating Groq-hosted language models.
- Designing Retrieval-Augmented Generation workflows.
- Extracting and processing PDF documents.
- Working with vector databases and similarity search.
- Converting natural-language questions into Pandas operations.
- Designing LLM-based tool selection.
- Building interactive applications using Streamlit.
- Creating PDF documents programmatically.
- Developing webhook-based integrations using Flask.
- Connecting conversational AI systems with WhatsApp through Twilio.
- Exploring multi-agent orchestration using LangGraph.
- Managing API keys securely using environment variables.

---

## 19. Contributing

Contributions and improvements are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Test the modified functionality.
5. Commit your changes with a meaningful message.
6. Push your branch.
7. Open a Pull Request.

Example:

```bash
git checkout -b feature/new-feature

git add .

git commit -m "feat: add new feature"

git push origin feature/new-feature
```

---

## 20. License

No license is currently specified for this repository.

Unless a license is added, the default copyright rules apply. Check the licensing terms of any datasets, documents, and third-party resources before redistributing them.

---

## Author

**Shravani Pataskar**

GitHub: [@procoder282](https://github.com/procoder282)

Project Repository: [Agentic Chatbot with RAG and Query Generator](https://github.com/procoder282/Agentic_Chatbot_with_RAG_and_Querygenerator)

---

*Built to explore the practical integration of Large Language Models, intelligent tool selection, document retrieval, structured data processing, and multi-agent conversational systems.*
