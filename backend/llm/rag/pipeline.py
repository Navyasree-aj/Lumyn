import fitz  # PyMuPDF
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS

def process_pdf(file_path):
    # 1. Extract text from PDF
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    
    # 2. Chunking
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = text_splitter.split_text(text)
    
    # 3. Create Embeddings (Local Model)
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # 4. Build Vector Store
    vector_store = FAISS.from_texts(chunks, embeddings)
    
    # 5. Save locally
    vector_store.save_local("vector_store/faiss_index")
    return "Document processed successfully."

def query_rag(question):
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = FAISS.load_local("vector_store/faiss_index", embeddings, allow_dangerous_deserialization=True)
    
    # Retrieve top 3 relevant chunks
    docs = vector_store.similarity_search(question, k=3)
    context = "\n".join([d.page_content for d in docs])
    return context