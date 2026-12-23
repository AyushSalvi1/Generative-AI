
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatGroq(model="openai/gpt-oss-20b")

out = StrOutputParser()

prompts = ChatPromptTemplate.from_messages([
    ("system", "You are a translator. Translate the input into {language}."),
    ("human", "{query}")
])

def transform_case(result: str):
    return result.upper()

chains = prompts | llm | out | transform_case

res = chains.invoke({
    "language": "Hindi",
    "query": "I love LangChain"
})

print(res)
