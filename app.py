import os
import faiss
import numpy as np
import PyPDF2
import time
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

# Configure Gemini
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Flask app
app = Flask(__name__)

# Global variables
document_chunks = []
vector_index = None

# -----------------------------
# Extract text from PDF
# -----------------------------
def extract_text_from_pdf(pdf_path):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text()

    return text


# -----------------------------
# Split text into chunks
# -----------------------------
def chunk_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


# -----------------------------
# Generate embeddings
# -----------------------------
def get_embedding(text):
    
    # client = genai.Client()

    result = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )

    return result.embeddings[0].values


# -----------------------------
# Build FAISS vector DB
# -----------------------------
def build_vector_store(chunks):
    global vector_index

    embeddings = []

    for chunk in chunks:
        embedding = get_embedding(chunk)
        embeddings.append(embedding)

        #time.sleep(1)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    vector_index = faiss.IndexFlatL2(dimension)
    vector_index.add(embeddings)

    return vector_index


# -----------------------------
# Retrieve relevant chunks
# -----------------------------
def retrieve_relevant_chunks(query, top_k=3):
    query_embedding = get_embedding(query)

    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = vector_index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        results.append(document_chunks[idx])

    return results


# -----------------------------
# Generate answer with Gemini
# -----------------------------
def generate_answer(question, contexts):

    context_text = "\n\n".join(contexts)

    prompt = f"""
    Answer the question using ONLY the provided context.

    Context:
    {context_text}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# -----------------------------
# Load PDF and create embeddings
# -----------------------------
def initialize_rag(pdf_path):
    global document_chunks

    text = extract_text_from_pdf(pdf_path)

    document_chunks = chunk_text(text)

    build_vector_store(document_chunks)


# Initialize system
initialize_rag("sample.pdf")

# -----------------------------
# Ask endpoint
# -----------------------------
@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.json

    question = data["question"]

    contexts = retrieve_relevant_chunks(question)

    answer = generate_answer(question, contexts)

    return jsonify({
        "question": question,
        "retrieved_context": contexts,
        "answer": answer
    })


@app.route("/")
def home():
    return "RAG PDF Chatbot API is running!"


if __name__ == "__main__":
    app.run(debug=True)