""" Step 1: Read the raw document from the data folder """

from langchain_community.document_loaders import TextLoader
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def load_document(filepath: str = config.DATA_FILE_PATH) -> list:
    """ Load the document from the specified file path. and return it as a list of LangChain documents """
    logger.info("LOADING DOCUMENTS from document '%s'", filepath)
    loader = TextLoader(filepath, encoding="utf-8")
    documents = loader.load()
    logger.info("Loaded %d document(s)", len(documents))
    return documents


