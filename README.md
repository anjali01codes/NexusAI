# NexusAI — Intelligent Knowledge & Research Platform

**Status: Work in Progress**

NexusAI is an evolving local-first AI knowledge and research platform designed to help users process documents, generate embeddings, retrieve relevant information, and interact with knowledge through large language models.

The project is being developed using Python, FastAPI, LangChain, Hugging Face Transformers and locally hosted AI models.

## Current Features

- **PDF Ingestion:** Extract text from PDF documents using PyPDF.
- **Text Processing:** Clean extracted text and divide it into manageable chunks.
- **Text Chunking:** Support for custom chunking and LangChain's recursive character splitter.
- **Local LLM Integration:** Qwen3-4B-Instruct-2507 integration using Hugging Face Transformers and 4-bit quantization.
- **Embedding Generation:** Generate normalized text embeddings using Sentence Transformers and all-MiniLM-L6-v2.
- **FastAPI Backend:** Initial API setup with a health-check endpoint.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI, Uvicorn |
| LLM | Qwen3-4B-Instruct-2507 |
| Model Framework | Hugging Face Transformers, PyTorch |
| Quantization | BitsAndBytes |
| Embeddings | Sentence Transformers, all-MiniLM-L6-v2 |
| Document Processing | PyPDF |
| Text Processing | LangChain |
| Frontend (planned) | Streamlit |

## Project Structure

```text
NexusAI/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   └── llm.py
│   ├── ingestion/
│   │   ├── pdf_loader.py
│   │   ├── text_processor.py
│   │   └── langchain_chunker.py
│   ├── retrieval/
│   │   └── embedding_model.py
│   └── main.py
├── data/
│   ├── raw/
│   └── processed/
├── frontend/
│   └── streamlit_app.py
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/anjali01codes/NexusAI.git
cd NexusAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the local Qwen model path:

```text
QWEN_MODEL_PATH=path/to/your/Qwen3-4B-Instruct-2507
```

Download the required models separately. Model files are not included in this repository.

### 5. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

Health endpoint:

```text
http://127.0.0.1:8000/health
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Development Roadmap

- [x] Initial FastAPI application
- [x] Local Qwen LLM wrapper
- [x] PDF text extraction
- [x] Text cleaning and chunking
- [x] Local embedding generation
- [ ] Complete document ingestion pipeline
- [ ] Vector database integration
- [ ] Semantic retrieval
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Hybrid retrieval (BM25 + dense search)
- [ ] Reranking and retrieval evaluation
- [ ] Web search integration
- [ ] Agentic tool calling and orchestration
- [ ] Streamlit user interface
- [ ] Evaluation and observability

## Project Status

NexusAI is actively under development. The current repository represents an early development snapshot. Some components are implemented independently and are not yet connected into a complete end-to-end application.

Features will be added, tested and documented incrementally.

## License

To be determined.