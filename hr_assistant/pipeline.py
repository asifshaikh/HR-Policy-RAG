"""Wire all the components together into one ready to use agent.
This is the single entry point that main.py (CLI) and app.py (Streamlit)
both call. Each step is handled by its own small module
"""
from hr_assistant import config
from hr_assistant.agent import create_hr_agent
from hr_assistant.tools import create_search_tool
from hr_assistant.llm import get_llm
from hr_assistant.document_loader import load_document
from hr_assistant.splitter import split_into_chunks
from hr_assistant.vector_store import (
    build_vector_store,
    save_vector_store,
    load_vector_store,
    get_retriever,
    vector_store_exists
)
from hr_assistant.logger import get_logger
from hr_assistant.tracing import check_langsmith_tracing
from hr_assistant.guadrails import check_input, REFUSAL_MESSAGE, check_output

logger = get_logger(__name__)

def build_vector_store_for_document(file_path: str = config.DATA_FILE_PATH):
    """ Load + Split + embed the document, reusing a saved index if we have one"""
    if vector_store_exists():
        print("Found a saved vector store on disk, loading it")
        logger.info("Vector store already exists on disk, resuing it")
        return load_vector_store()

    print("No saved vector store found, building one from scratch")
    logger.info("No saved vector store found, building one from scratch")
    documents = load_document(file_path)
    chunks = split_into_chunks(documents)
    print(f"Loaded '{file_path}' and split it into {len(chunks)} chunks")

    vector_store = build_vector_store(chunks)
    save_vector_store(vector_store)
    print("Vector store built and saved to disk for next time")
    return vector_store

def build_hr_assistant(file_path: str = config.DATA_FILE_PATH):
    """ Build the full RAG Agent, ready to answer questions"""
    logger.info("Building HR assistant...")
    config.check_api_keys()
    check_langsmith_tracing()

    vector_store = build_vector_store_for_document(file_path)
    retriever = get_retriever(vector_store)
    search_tool = create_search_tool(retriever)

    llm = get_llm()
    agent = create_hr_agent(llm,[search_tool])
    logger.info("HR Assistant is ready to take questions")
    return agent

def ask(agent,question):
    """ Ask the agent a question and return its final answer as plain text."""
    logger.info("User question: %s",question)
    # input guard - to get safe inputs 
    
    input_is_safe, _ = check_input(question)
    if not input_is_safe:
        return REFUSAL_MESSAGE
    
    response = agent.invoke({"messages": [{"role": "user", "content": question}]})
    answer = response["messages"][-1].content
    logger.info("Final answer: %s", answer)
    
    # output guard - to check if agent gives safe answer 
    output_is_safe, _ = check_output(answer)
    if not output_is_safe:
        return REFUSAL_MESSAGE
    return answer