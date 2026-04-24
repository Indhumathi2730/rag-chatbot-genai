# RAG Chatbot (GenAI Project)

This project implements a Retrieval-Augmented Generation (RAG) chatbot that answers user queries based on custom documents. It combines document retrieval using vector similarity with language model generation to provide context-aware responses.

---

## Features

* Load and process text documents
* Split documents into manageable chunks
* Generate embeddings for semantic understanding
* Store embeddings in a FAISS vector database
* Retrieve relevant context using similarity search
* Generate answers using a language model

---

## Tech Stack

* Python
* LangChain
* FAISS (Vector Database)
* HuggingFace Transformers
* Sentence Transformers

---

## Project Structure

```
rag-chatbot-genai/
│── app.py
│── requirements.txt
│── data/
│    └── sample.txt
│── README.md
│── .env
```

---

## How It Works

1. Load documents from the data folder
2. Split documents into smaller chunks
3. Convert text chunks into embeddings
4. Store embeddings in FAISS
5. Accept user query
6. Retrieve relevant chunks using similarity search
7. Pass retrieved context along with query to the language model
8. Generate the final response

---

## Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/Indhumathi2730/rag-chatbot-genai.git
cd rag-chatbot-genai
```

### 2. Create a virtual environment

```
python -m venv .venv
```

### 3. Activate the environment

```
# Windows
.venv\Scripts\activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run the application

```
python app.py
```

---

## Example

Input:

```
How many leaves do employees get?
```

Output:

```
Employees get 20 paid leaves.
```

---

## Future Improvements

* Add PDF document support
* Improve response quality with advanced language models
* Build a web interface using Streamlit
* Deploy the application

---

## Key Concepts

* Embeddings
* Vector similarity search
* FAISS vector database
* Retrieval-Augmented Generation (RAG)

---

## Author

Indhumathi
