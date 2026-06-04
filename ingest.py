from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

PDF_FILE = "API Documentation Partial.pdf"

print("Loading PDF...")

loader = PyPDFLoader(PDF_FILE)
documents = loader.load()

full_text = "\n".join([doc.page_content for doc in documents])

print("\n=== SANITY CHECK ===")
print("Total Characters:", len(full_text))
print("\nSample Text:\n")
print(full_text[:500])

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("\nTotal Chunks:", len(chunks))

print("\nCreating embeddings...")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectordb = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="chroma_db"
)

print("\nVector DB created successfully!")