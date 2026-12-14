# HR Policy RAG Assistant

An HR policy question-answering assistant built with retrieval-augmented generation (RAG). It searches the supplied employee handbook before responding, so answers are based on the policy text rather than on the model's general knowledge.

The project includes two ways to use the assistant:

- A conversational Streamlit web interface.
- A command-line demo that runs a few sample HR-policy questions.

## Demo

https://github.com/user-attachments/assets/71175df5-1807-43fa-a2bd-6acc107ddd91

> The demo file is included in this repository at `assets/demo.mp4`. Open the link above to play or download it if your README viewer does not render local MP4 files inline.

## What it does

The assistant answers questions about the sample company handbook in `data/hr-policy.txt`, including leave, work-from-home, probation, notice period, reimbursement, conduct, attendance, overtime, security, conflicts of interest, learning, and grievance policies.

For every question, the agent is instructed to call the HR-policy search tool first. If the relevant information is not present in the retrieved policy excerpts, it should say that it does not know rather than invent an answer.

## Tech stack

| Technology                  | Purpose                                                             |
| --------------------------- | ------------------------------------------------------------------- |
| Python                      | Application language and command-line entry point                   |
| LangChain                   | Document loading, chunking, retrieval tool, and agent orchestration |
| Groq API (`langchain-groq`) | Fast chat-model inference for the final answer                      |
| Jina Embeddings API         | Converts policy chunks and questions into vectors                   |
| FAISS                       | Local similarity-search index persisted under `data/faiss_index/`   |
| Streamlit                   | Chat-style web UI                                                   |
| `uv`                        | Fast Python environment and dependency management                   |

## How it works

```text
data/hr-policy.txt
        │
        ▼
TextLoader → RecursiveCharacterTextSplitter → Jina embeddings → FAISS index
                                                               │
Employee question → LangChain agent + Groq LLM → search_hr_policy tool
                                                               │
                                                               ▼
                                                Top policy passages → answer
```

1. The app loads the HR handbook from `data/hr-policy.txt`.
2. It divides the document into overlapping chunks (500 characters with a 50-character overlap).
3. Jina turns those chunks into embeddings and FAISS saves them as a local searchable index.
4. When someone asks a question, the Groq-powered agent calls `search_hr_policy`.
5. The tool retrieves the three most relevant chunks from FAISS, and the agent produces an answer grounded in those results.

The first launch creates `data/faiss_index/`. Later launches reuse that index, making startup faster. If you edit `data/hr-policy.txt`, delete `data/faiss_index/` before launching again to force a rebuild.

## Prerequisites

- Python 3.10 or later
- A [Groq API key](https://console.groq.com/keys)
- A [Jina AI API key](https://jina.ai/embeddings/)
- `uv`

## Getting started

Run the commands below from the repository root.

### 1. Install `uv`

On Windows PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

On macOS or Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Restart your terminal if `uv` is not immediately available, then verify the installation:

```bash
uv --version
```

### 2. Create and activate a virtual environment

```bash
uv venv venv
```

Activate it with the command for your shell:

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
uv pip install faiss-cpu
```

`faiss-cpu` is installed separately because the application imports FAISS, while the current `requirements.txt` does not yet declare that package.

### 4. Configure API keys

Copy the example environment file and add your keys:

```powershell
Copy-Item example.env .env
```

```bash
# macOS/Linux
cp example.env .env
```

Set the following values in `.env`:

```env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key
```

Do not commit `.env`; it is already excluded by `.gitignore`.

### 5. Start the Streamlit UI

```bash
streamlit run app.py
```

Streamlit will print a local URL—usually `http://localhost:8501`—where you can chat with the assistant.

### 6. Run the command-line demo

In another terminal, or after stopping Streamlit, run:

```bash
python main.py
```

The CLI builds the assistant and asks three predefined questions about annual leave, probation notice period, and work from home.

## Project structure

```text
.
├── app.py                 # Streamlit chat interface
├── main.py                # Command-line demonstration
├── requirements.txt       # Python dependencies
├── example.env            # Template for required API-key variables
├── data/
│   └── hr-policy.txt      # Source HR policy handbook
├── assets/
│   └── demo.mp4           # Recorded project demonstration
├── hr_assistant/          # Reusable RAG application package
├── rag.ipynb              # Exploratory notebook / prototype
├── groq-test.py           # Script for checking Groq connectivity
└── model-check.py         # Script for checking model configuration
```

## `hr_assistant` package

| File                 | Responsibility                                                                                                                       |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `__init__.py`        | Marks `hr_assistant` as a Python package.                                                                                            |
| `config.py`          | Loads `.env`, centralizes API keys, file paths, model names, chunk settings, retrieval count, system prompt, and API-key validation. |
| `document_loader.py` | Reads the source handbook with LangChain's `TextLoader`.                                                                             |
| `splitter.py`        | Splits loaded documents into overlapping, retrieval-friendly chunks.                                                                 |
| `embeddings.py`      | Creates the Jina embeddings client using the configured embedding model.                                                             |
| `vector_store.py`    | Builds, persists, reloads, and queries the local FAISS index.                                                                        |
| `tools.py`           | Wraps the retriever as the `search_hr_policy` tool available to the agent.                                                           |
| `llm.py`             | Creates the Groq chat model used to formulate answers.                                                                               |
| `agent.py`           | Creates the LangChain agent and attaches its system prompt and tools.                                                                |
| `pipeline.py`        | Connects all pieces into `build_hr_assistant()` and exposes `ask()` for both the UI and CLI.                                         |

## Configuration

The default configuration lives in `hr_assistant/config.py`:

- Chat model: `openai/gpt-oss-20b` through Groq
- Embedding model: `jina-embeddings-v2-base-en`
- Chunk size / overlap: `500` / `50`
- Retrieved chunks per question: `3`

Change these values in `config.py` to experiment with model, retrieval, or chunking behavior.

## Future phases

1. ~~**Logging:** Add structured logs for startup, index creation, retrievals, latency, errors, and user requests—with sensitive data redacted.~~ **completed✔️**
2. **Guardrails:** Add prompt-injection defenses, input/output validation, PII detection and redaction, content policies, and answer citations or confidence thresholds.
3. **Observability:** Instrument traces, metrics, and evaluation datasets to monitor retrieval quality, tool usage, response latency, token cost, and groundedness over time.
4. **Dockerization:** Package the application in Docker with environment-variable configuration, persistent index storage, and a production-ready Streamlit deployment path.
5. **Cloud vector databases:** Replace or complement local FAISS with a managed vector database such as Qdrant Cloud, Pinecone, Weaviate, or a cloud-hosted PostgreSQL/pgvector deployment for scalable, multi-user retrieval.
