import time
import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from config.db import history_col

genai.configure(api_key="AIzaSyADVzPdi02iVFomiXifFQhLZiyOMC0NV84")
model = genai.GenerativeModel('gemini-2.5-flash')

def load_vector_store():
    with open("data/legal_data.txt", "r", encoding="utf-8") as f:
        text_data = f.read()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text_data)
    embeddings = HuggingFaceEmbeddings(model_name="law-ai/InLegalBERT")
    return FAISS.from_texts(chunks, embedding=embeddings)

vector_store = load_vector_store()
db_retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})

def get_response(username, prompt):
    context = db_retriever.get_relevant_documents(prompt)
    context_text = "\n".join([doc.page_content for doc in context])

    full_prompt = f"""
    As a legal chatbot specializing in Indian law, provide accurate responses.
    CONTEXT: {context_text}
    QUESTION: {prompt}
    ANSWER:
    """
    response = model.generate_content(full_prompt).text

    history_col.insert_one({
        "username": username,
        "query": prompt,
        "response": response,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    })
    return response
