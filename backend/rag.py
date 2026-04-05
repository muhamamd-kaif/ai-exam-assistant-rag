from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
import os
import uuid

load_dotenv()


# PDF Processing

def process_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=200
    )
    return splitter.split_documents(docs)


# Embedding & Vector Store

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

def store_in_db(chunks, base_dir="db"):
    # Unique folder for each PDF
    file_id = str(uuid.uuid4())
    persist_dir = os.path.join(base_dir, file_id)
    os.makedirs(persist_dir, exist_ok=True)

    db = Chroma.from_documents(
        chunks,
        embedding=embedding,
        persist_directory=persist_dir
    )
    return db, persist_dir

def get_retriever(db):
    return db.as_retriever(search_kwargs={"k": 7})


# LLM Setup

llm = ChatMistralAI(model="mistral-small-2506")


# Helper: Clean text

def clean_text(text):
    return text.replace("###", "").replace("**", "").replace("*", "").strip()


# Ask Question

def ask_question(retriever, question):
    # Use public method if exists, else fallback
    try:
        docs = retriever.get_relevant_documents(question)
    except AttributeError:
        docs = retriever._get_relevant_documents(question, run_manager=None)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an AI exam assistant. Answer the question based **only** on the context below.
Do not guess if the answer is not in the context.
Provide clear, concise, and complete answer.

Context:
{context}

Question:
{question}

Answer:
"""
    answer = llm.invoke(prompt)
    return clean_text(answer.content)


# Generate MCQs

def generate_mcq(retriever):
    try:
        docs = retriever.get_relevant_documents("important topics")
    except AttributeError:
        docs = retriever._get_relevant_documents("important topics", run_manager=None)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
Generate 5 MCQs with 4 options each and indicate the correct answer.
Format like:

1. Question?
A) Option
B) Option
C) Option
D) Option *(Correct Answer)*

Context:
{context}
"""
    mcqs = llm.invoke(prompt)
    return clean_text(mcqs.content)


# Generate Questions

def generate_questions(retriever):
    try:
        docs = retriever.get_relevant_documents("exam questions")
    except AttributeError:
        docs = retriever._get_relevant_documents("exam questions", run_manager=None)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"Generate important short and long questions:\n{context}"
    questions = llm.invoke(prompt)
    return clean_text(questions.content)


# Generate Summary

def generate_summary(retriever):
    try:
        docs = retriever.get_relevant_documents("summary")
    except AttributeError:
        docs = retriever._get_relevant_documents("summary", run_manager=None)

    context = "\n".join([doc.page_content for doc in docs])
    prompt = f"Summarize the following content in bullet points:\n{context}"
    summary = llm.invoke(prompt)
    return clean_text(summary.content)