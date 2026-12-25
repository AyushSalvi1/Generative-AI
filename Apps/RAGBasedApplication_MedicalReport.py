
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import InMemoryVectorStore

load_dotenv()

# Document Loading
loader = PyPDFLoader(r"C:\GENAI\Apps\sterling-accuris-pathology-sample-report-unlocked.pdf")
docs = loader.load()

# Text Splitting
splitters = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=300
)
docs = splitters.split_documents(docs)

# Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview"
)

# Vector Database
vector_db = InMemoryVectorStore.from_documents(
    documents=docs,
    embedding=embeddings
)

# User Query
query = input("Enter your question: ")

# Similarity Search
documents = vector_db.similarity_search(query=query, k=2)

context = "\n\n".join(doc.page_content for doc in documents)

# Prompt
prompt = f"""
You are a precise question-answering assistant.

Instructions:
1. Answer using ONLY the provided context.
2. Give a short and direct answer.
3. Do not provide explanations unless requested.
4. Do not add introductory phrases.
5. Do not use markdown formatting.
6. If the answer is unavailable, respond with "Information not found."

Context:
{context}

Question:
{query}

Return ONLY the answer.
"""

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

answer = llm.invoke(prompt)

# Extract Plain Text
if isinstance(answer.content, list):
    output = " ".join(
        item["text"]
        for item in answer.content
        if isinstance(item, dict) and item.get("type") == "text"
    )
else:
    output = answer.content

print("\nAnswer:", output.strip())
