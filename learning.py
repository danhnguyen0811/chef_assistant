from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatOpenAI(model="gpt-4o")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain things as if talking to a 6 year-old. Keep it simple and use an analogy"),
    ("user", "{topic}")
])
parser = StrOutputParser()
chain = prompt | model | parser
res = chain.invoke({"topic": "How does the immune system work?"})
print(res)

