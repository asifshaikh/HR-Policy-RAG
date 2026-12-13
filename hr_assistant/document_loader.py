""" Step 1: Read the raw document from the data folder """

from langchain_community.document_loaders import TextLoader
from hr_assistant import config

def load_document(filepath: str = config.DATA_FILE_PATH) -> list:
    """ Load the document from the specified file path. and return it as a list of LangChain documents """
    loader = TextLoader(filepath, encoding="utf-8")
    documents = loader.load()
    return documents


