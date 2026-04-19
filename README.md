# 📚 AI Exam Assistant using RAG (Retrieval-Augmented Generation)

An AI-powered exam preparation assistant that allows users to upload PDFs and interact with their study material intelligently. The system can answer questions, generate MCQs, provide summaries, and create practice questions using a Retrieval-Augmented Generation (RAG) pipeline.

## 🚀 Features

- 📄 Upload PDF documents (notes, books, lectures)  
- ❓ Ask context-aware questions from your PDFs  
- 🧠 AI-generated accurate answers using RAG  
- 📝 Generate MCQs from study material  
- 📚 Create short & long exam-style questions  
- 📄 Summarize documents into key points  
- 💬 Chat-style interaction with uploaded documents  

## 🏗️ System Architecture

1. PDF Upload (Streamlit UI)  
2. Text Extraction & Chunking (LangChain)  
3. Embedding Generation (Sentence Transformers)  
4. Vector Storage (ChromaDB)  
5. Retrieval-Augmented Generation (RAG)  
6. LLM Response Generation (Mistral AI)  

## ⚙️ Tech Stack

Frontend: Streamlit  
Backend: FastAPI  
LLM: Mistral AI (mistral-small-2506)  
Embeddings: Sentence Transformers (all-mpnet-base-v2)  
Vector DB: ChromaDB  
Frameworks: LangChain  
Language: Python  

## 📁 Project Structure

.
├── main.py # FastAPI backend  
├── rag.py # RAG pipeline logic  
├── app.py # Streamlit frontend  
├── requirements.txt  
├── uploads/ # Uploaded PDFs  
├── db/ # Vector database storage  

## 🔧 Installation & Setup

### 1️⃣ Clone repository
git clone https://github.com/your-username/ai-exam-assistant-rag  
cd ai-exam-assistant-rag  

### 2️⃣ Create virtual environment
python -m venv venv  
venv\Scripts\activate (Windows)  
source venv/bin/activate (Mac/Linux)  

### 3️⃣ Install dependencies
pip install -r requirements.txt  

### 4️⃣ Create .env file
MISTRAL_API_KEY=your_api_key_here  

### 5️⃣ Run backend
uvicorn main:app --reload  

### 6️⃣ Run frontend
streamlit run app.py  

## 📌 API Endpoints

POST /upload → Upload PDF  
POST /ask → Ask questions  
GET /mcq → Generate MCQs  
GET /questions → Generate short/long questions  
GET /summary → Generate summary  

## 🧠 How It Works

PDF is uploaded  
→ split into chunks  
→ converted into embeddings  
→ stored in ChromaDB  
→ user query retrieves relevant chunks  
→ sent to Mistral AI  
→ AI generates final answer  

## 🎯 Future Improvements

- Authentication system  
- Cloud deployment (AWS / Render / HF Spaces)  
- Chat history  
- Mobile UI  
- Analytics dashboard  
- Export answers as PDF  

## 👨‍💻 Author

Muhammad Kaif  
GitHub: your-username  

## ⭐ If you like this project

Give it a star ⭐ on GitHub