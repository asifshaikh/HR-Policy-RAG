""" Step 3: Create embeddings for the text chunks """
from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config

def get_embeddings_model():
    """ Return a Jina embeddings model. Read JINA_API_KEY from the environment variables. """
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)