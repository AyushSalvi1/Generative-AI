from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeVectorStore

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

# Read PDFs
loader = DirectoryLoader("pdfs/", glob="*.pdf", loader_cls=PyPDFLoader)
documents = loader.load()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(documents)

# Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)
 
# Store in Pinecone
vectorstore = PineconeVectorStore.from_documents(
    chunks,
    embeddings,
    index_name="rag-index"
)

# Retrieve relevant chunks
retriever = vectorstore.as_retriever()

# Ask question
query = input("Enter your question: ")

docs = retriever.invoke(query)

context = "\n".join([doc.page_content for doc in docs])

# Generate answer
response = llm.invoke(
    f"Answer using the following context:\n{context}\nQuestion: {query}"
)

print(response.content)