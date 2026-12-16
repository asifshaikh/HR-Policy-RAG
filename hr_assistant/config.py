""" All the configuration variables are defined here. """
import os
from dotenv import load_dotenv

load_dotenv()

## ENV / SECRETS
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")

## GUARDRAIL MODEL
GUARD_MODEL_NAME = "openai/gpt-oss-safeguard-20b"

## TRACING
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING")
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT")

## DATA PATHS / VECTOR STORE PATH
DATA_FILE_PATH = os.path.join("data", "hr-policy.txt")

VECTOR_STORE_PATH = os.path.join("data", "faiss_index")

## MODEL CONFIGS
LLM_MODEL_NAME = "openai/gpt-oss-20b"

EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"

## CHUNK / TEXT SPLITTING CONFIGS
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# RETRIEVAL CONFIGS
TOP_K_RESULTS = 3

## SYSTEM PROMPT CONFIGS
SYSTEM_PROMPT = (
    "You are a friendly HR Assistant."
    "You work at PersistLatent Systems"
    "Always use the search_hr_policy tool to look up facts before answering."
    "If the answer isn't in the search results, say you don't know instead of guessing."
)

## check api keys
def check_api_keys() -> None:
    """ Stop early if the API keys are not set in the environment variables. """
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set in the environment variables.")
    if not JINA_API_KEY:
        raise ValueError("JINA_API_KEY is not set in the environment variables.")