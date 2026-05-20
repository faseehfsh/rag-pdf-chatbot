# 📚 PDF Question Answering RAG System using Gemini + FAISS

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Gemini](https://img.shields.io/badge/Gemini-AI-orange?style=for-the-badge&logo=google)
![FAISS](https://img.shields.io/badge/FAISS-VectorDB-green?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-Backend-black?style=for-the-badge&logo=flask)
![RAG](https://img.shields.io/badge/RAG-Retrieval%20Augmented%20Generation-purple?style=for-the-badge)

</p>

---

## 🚀 Project Overview

This project is a **Retrieval-Augmented Generation (RAG)** application that allows users to **ask questions about a PDF document**.

Instead of relying only on LLM knowledge, the system:

✅ Extracts text from PDFs  
✅ Splits content into chunks  
✅ Generates embeddings using **Gemini-Embedding-2**  
✅ Stores vectors in **FAISS**  
✅ Retrieves relevant content using similarity search  
✅ Generates grounded answers using **Gemini 2.5 Flash**

---

# ✨ Features

🔹 PDF Text Extraction  
🔹 Semantic Search using Vector Embeddings  
🔹 FAISS Vector Database  
🔹 Gemini-powered Question Answering  
🔹 REST API using Flask  
🔹 Lightweight and Easy to Run

---

# 🧠 What is RAG?

**RAG (Retrieval-Augmented Generation)** combines:

### 🔍 Retrieval
Find relevant information from external data.

### 🤖 Generation
Use an LLM to generate accurate answers using retrieved context.

Unlike traditional LLM systems, RAG can:

- Reduce hallucinations
- Use private documents
- Work with updated information
- Provide context-aware responses

---

# 🏗️ System Architecture

```text
                    ┌──────────────┐
                    │     PDF      │
                    └──────┬───────┘
                           │
                           ▼
                ┌────────────────────┐
                │ Text Extraction    │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Text Chunking      │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Gemini Embeddings  │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ FAISS Vector Store │
                └─────────┬──────────┘
                          │
          User Question   │
                          ▼
                ┌────────────────────┐
                │ Similarity Search  │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Relevant Chunks    │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Gemini 2.5 Flash   │
                │ Answer Generation  │
                └────────────────────┘
```

---

# 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Backend | Flask |
| LLM | Gemini 2.5 Flash |
| Embeddings | Gemini Embedding 2 |
| Vector DB | FAISS |
| PDF Parsing | PyPDF2 |
| Environment | python-dotenv |

---

# 📂 Project Structure

```bash
rag-pdf-app/
│
├── app.py
├── sample.pdf
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd rag-pdf-app
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install flask google-genai faiss-cpu PyPDF2 numpy python-dotenv
```

---

# 🔑 Configure Gemini API Key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

Get your API key from:

👉 Google AI Studio

---

# ▶️ Run Application

Start the server:

```bash
python app.py
```

Flask runs at:

```bash
http://127.0.0.1:5000
```

---

# 🧪 API Testing

### POST Request

```text
/ask
```

### Example JSON

```json
{
  "question": "What is machine learning?"
}
```

---

## Sample Response

```json
{
  "question": "What is machine learning?",
  "retrieved_context": [
    "...relevant chunk..."
  ],
  "answer": "Machine learning is..."
}
```

---


# 🔥 Future Improvements

Possible upgrades:

- Streamlit UI
- Drag & Drop PDF Upload
- ChromaDB / Pinecone
- Hybrid Search
- Conversation Memory
- LangChain Integration
- Multi-PDF Support

---

# ⭐ Acknowledgements

Built using:

- Google Gemini API
- FAISS
- Flask
- PyPDF2

---

<p align="center">

### 🌟 If you found this project useful, give it a star!

</p>
