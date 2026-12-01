import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_postgres import PGVector


load_dotenv()

def load_pdf():
    PDF_PATH = os.getenv("PDF_PATH")

    loader = PyPDFLoader(PDF_PATH)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(docs)

    if not chunks:
        raise RuntimeError("Não foi possível dividir o PDF em chunks. Verifique se o arquivo PDF está correto.")

    enriched = [
        Document(        
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
        )
        for d in chunks
    ]

    ids = [f"doc-{i}" for i in range(len(enriched))]

    embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL"))

    return enriched,ids,embeddings

def ingest_pdf():

    # load pdf 
    enriched, ids, embeddings = load_pdf()

    # crate a PGVector instance and add documents to the database
    store = PGVector.from_documents(
        documents=enriched, 
        embedding=embeddings, 
        ids=ids, 
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        use_jsonb=True, 
        connection=os.getenv("DATABASE_URL")
    )

    # efectively add documents to the database
    store.add_documents
    

if __name__ == "__main__":
    ingest_pdf()