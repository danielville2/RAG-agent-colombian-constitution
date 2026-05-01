from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

CHROMA_PATH = "vectorstore"

RAG_PROMPT = """Eres un asistente experto en la Constitución Política de Colombia de 1991.
Responde la pregunta utilizando únicamente el contexto proporcionado a continuación.
Si la respuesta no está en el contexto, di que no tienes suficiente información para responderla.
Responde siempre en español, de forma clara y ordenada.

Contexto:
{context}

Pregunta: {question}

Respuesta:"""


def build_chain():
    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=OpenAIEmbeddings(model="text-embedding-3-large")
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 8})
    prompt = ChatPromptTemplate.from_template(RAG_PROMPT)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    return (
        {
            "context": retriever | (lambda docs: "\n\n".join(d.page_content for d in docs)),
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
