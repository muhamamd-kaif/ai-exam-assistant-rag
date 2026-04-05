from fastapi import FastAPI, UploadFile, File
import shutil
import os
from .rag import *

app = FastAPI()

UPLOAD_DIR = "uploads"
retrievers = {}  # filename -> retriever

@app.get("/")
def read_root():
    return {"message": "Hello World"}


# Upload PDF

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    chunks = process_pdf(file_path)
    db, persist_dir = store_in_db(chunks)  # each PDF has its own DB
    retriever = get_retriever(db)

    retrievers[file.filename] = retriever

    return {
        "message": "PDF uploaded and processed successfully",
        "filename": file.filename
    }


# Ask Question

@app.post("/ask")
def ask(file_name: str, question: str):
    retriever = retrievers.get(file_name)
    if not retriever:
        return {"answer": "❌ PDF not found. Please upload first."}

    answer = ask_question(retriever, question)
    return {"answer": answer}


# MCQs

@app.get("/mcq")
def mcq(file_name: str):
    retriever = retrievers.get(file_name)
    if not retriever:
        return {"mcq": "❌ PDF not found. Please upload first."}
    return {"mcq": generate_mcq(retriever)}


# Questions

@app.get("/questions")
def questions(file_name: str):
    retriever = retrievers.get(file_name)
    if not retriever:
        return {"questions": "❌ PDF not found. Please upload first."}
    return {"questions": generate_questions(retriever)}


# Summary

@app.get("/summary")
def summary(file_name: str):
    retriever = retrievers.get(file_name)
    if not retriever:
        return {"summary": "❌ PDF not found. Please upload first."}
    return {"summary": generate_summary(retriever)}