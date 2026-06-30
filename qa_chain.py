from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import config


def get_llm():
    if config.LLM_PROVIDER == "anthropic":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=config.LLM_MODEL, temperature=config.LLM_TEMPERATURE)
    if config.LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=config.LLM_MODEL, temperature=config.LLM_TEMPERATURE)
    if config.LLM_PROVIDER == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=config.LLM_MODEL, temperature=config.LLM_TEMPERATURE)
    raise ValueError(f"Unknown LLM provider: {config.LLM_PROVIDER}")


def format_docs(docs):
    # Join retrieved Document objects into a single plain-text context string
    text = "\n\n".join(doc.page_content for doc in docs)
    return text


def build_qa_chain(vectorstore):
    prompt = PromptTemplate.from_template("""
You are a helpful assistant that answers questions based only on the provided document context.
If the answer is not found in the context, say "I couldn't find that in the document."

Context:
{context}

Question: {question}

Answer:""")

    llm = get_llm()
    retriever = vectorstore.as_retriever(search_kwargs={"k": config.RETRIEVAL_K})

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain
