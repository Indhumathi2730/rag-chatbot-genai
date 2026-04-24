import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS

# FREE embeddings + LLM
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

# Load env (not needed now, but keep for future)
load_dotenv()

# Step 1: Load Data
loader = TextLoader("./data/sample.txt", encoding="utf-8")
documents = loader.load()

# Step 2: Split Data
text_splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20)
docs = text_splitter.split_documents(documents)

# Step 3: Embeddings (FREE)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Step 4: Vector DB
db = FAISS.from_documents(docs, embeddings)

# Step 5: User Query
query = input("Ask something: ")

# Step 6: Retrieve relevant docs
retrieved_docs = db.similarity_search(query)

# Step 7: Create context
context = " ".join([doc.page_content for doc in retrieved_docs])

# Step 8: FREE LLM (local)
pipe = pipeline("text-generation", model="gpt2")
llm = HuggingFacePipeline(pipeline=pipe)

prompt = f"""
Answer the question based on the context below:

Context:
{context}

Question:
{query}
"""

# Step 9: Generate answer
response = llm.invoke(prompt)

print("\nAnswer:\n", response)