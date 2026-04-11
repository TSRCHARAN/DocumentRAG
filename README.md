# DocumentRAG - Document Retrieval Augmented Generation System

A FastAPI-based Retrieval Augmented Generation (RAG) system that combines document storage, semantic search, and AI-powered responses using Google Generative AI.

## Features

- 📄 **Document Storage & Indexing**: Upload and automatically chunk documents for semantic search
- 🔍 **Semantic Search**: FAISS-based vector similarity search with Google embeddings
- 💬 **AI-Powered Chat**: Integration with Google Generative AI for intelligent responses
- 💾 **Persistent Storage**: Database models for documents and chat history
- 🔐 **Configuration Management**: Environment-based settings using dotenv
- ⚡ **FastAPI Backend**: Modern async Python API

## Project Structure

```
DocumentRAG/
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── core/
│   └── config.py           # Configuration settings
├── db/
│   ├── database.py         # Database connection & session
│   ├── init_db.py          # Database initialization
│   └── models.py           # SQLAlchemy data models
├── models/
│   └── schemas.py          # Pydantic request/response schemas
├── routes/
│   ├── chat.py             # Chat endpoints
│   └── document.py         # Document management endpoints
├── services/
│   ├── ai_service.py       # Google AI integration
│   ├── rag_service.py      # RAG core logic & FAISS indexing
│   └── memory_service.py   # Conversation memory management
└── storage/
    ├── faiss.index         # FAISS vector index
    └── chunks.pkl          # Cached document chunks
```

## Installation

### Prerequisites
- Python 3.9+
- pip

### Setup

1. **Clone the repository**
   ```bash
   cd DocumentRAG
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv documentrag
   source documentrag/Scripts/activate  # Windows
   # or
   source documentrag/bin/activate      # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   DATABASE_URL=sqlite:///documents.db
   ```

5. **Initialize the database**
   ```bash
   python -c "from db.init_db import init_db; init_db()"
   ```

## Usage

### Start the Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### API Endpoints

#### Documents
- **POST** `/documents/upload` - Upload and index a document
- **GET** `/documents/` - List all documents
- **GET** `/documents/{id}` - Get document details
- **DELETE** `/documents/{id}` - Delete a document

#### Chat
- **POST** `/chat/message` - Send a message and get AI response
- **GET** `/chat/history` - Get conversation history
- **DELETE** `/chat/history` - Clear conversation history

### Example: Upload Document and Chat

```python
import requests

BASE_URL = "http://localhost:8000"

# Upload a document
with open("document.txt", "r") as f:
    response = requests.post(
        f"{BASE_URL}/documents/upload",
        files={"file": f}
    )
    print(response.json())

# Send a chat message
response = requests.post(
    f"{BASE_URL}/chat/message",
    json={"message": "What is this document about?"}
)
print(response.json())
```

## Configuration

The system is configured through `core/config.py`:

- **GOOGLE_API_KEY**: Google Generative AI API key (required)
- **DATABASE_URL**: Database connection string
- **EMBEDDING_MODEL**: Google embedding model (default: text-embedding-004)
- **GENERATIVE_MODEL**: Google generative model (default: gemini-2.0-flash)
- **FAISS_DIMENSION**: Embedding vector dimension (default: 3072)

## How It Works

### Document Processing Pipeline

1. **Upload**: Document text is received via the upload endpoint
2. **Chunking**: Text is split into semantic chunks (~500 characters)
3. **Embedding**: Each chunk is converted to a vector using Google embeddings
4. **Indexing**: Vectors are stored in FAISS index with metadata in pickle file
5. **Persistence**: Index and chunks are saved to disk

### RAG Query Pipeline

1. **Query Embedding**: User query is embedded using the same model
2. **Semantic Search**: FAISS finds top-k similar chunks (k=5 by default)
3. **Context Assembly**: Relevant chunks are combined as context
4. **AI Generation**: Google Generative AI creates a response using the context
5. **Response**: Result is returned to the user

## Dependencies

Main dependencies:
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM for database
- **FAISS** - Vector similarity search
- **Google Generative AI** - LLM and embeddings
- **python-dotenv** - Environment variable management
- **Pydantic** - Data validation

See `requirements.txt` for complete list and versions.


## Troubleshooting

### FAISS Index Corruption
If the FAISS index becomes corrupted, it will be automatically recreated on next run.

### Embedding Dimension Mismatch
Ensure the `FAISS_DIMENSION` matches your embedding model's output dimension.

### Database Connection Issues
Check that `DATABASE_URL` is correctly formatted and the database file has appropriate permissions.

## Performance Considerations

- Document chunks are limited to ~500 characters for optimal retrieval
- FAISS uses L2 distance by default (Euclidean distance)
- Vector dimension: 3072 (Google text-embedding-004)
- Default k-value for retrieval: 5 similar chunks
