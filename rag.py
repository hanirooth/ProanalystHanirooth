import os

# Disable OpenTelemetry telemetry to avoid Python 3.14 protobuf incompatibility
os.environ["OTEL_SDK_DISABLED"] = "true"

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectordb = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding_model
)

def retrieve(query):
    docs = vectordb.similarity_search(query, k=8
                                      )
    return docs


if __name__ == "__main__":

    question = "How long is an OAuth access token valid?"

    results = retrieve(question)

    print("\nTOP 3 CHUNKS\n")

    for i, doc in enumerate(results, start=1):
        print(f"\n--- Chunk {i} ---\n")
        print(doc.page_content)