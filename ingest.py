import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

DATA_DIR        = "data"
VECTORSTORE_DIR = "vectorstore"
api_key         = os.getenv("GEMINI_API_KEY", "")

def load_documents():
    documents = []
    if not os.path.exists(DATA_DIR):
        return documents

    for fname in os.listdir(DATA_DIR):
        fpath = os.path.join(DATA_DIR, fname)
        try:
            if fname.endswith(".txt"):
                loader = TextLoader(fpath, encoding="utf-8")
                documents.extend(loader.load())
                print(f"  ✅ Loaded TXT: {fname}")
            elif fname.endswith(".pdf"):
                loader = PyPDFLoader(fpath)
                documents.extend(loader.load())
                print(f"  ✅ Loaded PDF: {fname}")
        except Exception as e:
            print(f"  ❌ Failed to load {fname}: {e}")
    return documents

def ingest():
    if not api_key:
        print("❌ GEMINI_API_KEY not found in .env file.")
        return

    print(f"\n📂 Loading files from /{DATA_DIR} ...\n")
    documents = load_documents()

    if not documents:
        print("❌ No documents found in /data.")
        return

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", ".", " "]
    )
    chunks = splitter.split_documents(documents)
    print(f"✂️  Split into {len(chunks)} chunks.")

    # Generate Embeddings (CRITICAL: Using the new "gemini" model name)
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )

    # Store in Chroma
    print(f"💾 Saving vectorstore to /{VECTORSTORE_DIR} ...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=VECTORSTORE_DIR
    )
    print(f"\n🎉 Done! Now run: streamlit run app.py")

if __name__ == "__main__":
    ingest()