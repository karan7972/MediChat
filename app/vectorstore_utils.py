from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def create_faiss_index(text):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
    index = FAISS.from_texts(text, embeddings)
    return index

def retrieve_similar_documents(faiss_index,query, top_k=4):
    relevant_chunks = faiss_index.similarity_search(query, k=top_k)
    return relevant_chunks 