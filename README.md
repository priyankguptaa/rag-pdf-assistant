# PDF RAG Application

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their content. The application retrieves relevant information from uploaded documents and uses Google's Gemini models to generate context-aware answers with source references.

## 🚀 Features

- **PDF Upload:** Upload PDF documents through a React frontend.
- **Document Processing:** Extract text from PDFs and split it into smaller chunks.
- **Vector Embeddings:** Generate embeddings using Google's Gemini embedding model.
- **Vector Database:** Store and retrieve document embeddings using ChromaDB.
- **Semantic Search:** Retrieve relevant document chunks based on user questions.
- **AI-Powered Answers:** Generate answers using Gemini-3.5-Flash-lite.
- **Source References:** Display source document names and page numbers.
- **RAG Workflow:** Implement retrieval and generation using LangGraph.
- **Dockerized Application:** Run frontend and backend independently using Docker Compose.
- **Persistent Storage:** Preserve uploaded PDFs and ChromaDB data using Docker volumes.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Backend | Python, FastAPI |
| AI / LLM | Google Gemini 3.5 Flash lite |
| Embeddings | Gemini Embedding 001 |
| RAG Framework | LangChain, LangGraph |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Containerization | Docker, Docker Compose |
| Package Management | uv, npm |

## 🏗️ Architecture

1. User uploads a PDF through the React frontend.
2. FastAPI receives the PDF and extracts its text.
3. Extracted text is split into smaller chunks.
4. Gemini generates embeddings for each chunk.
5. ChromaDB stores the embeddings and document metadata.
6. User submits a question through the chat interface.
7. LangGraph executes the RAG workflow:
   - Retrieve relevant document chunks.
   - Generate an answer using Gemini and retrieved context.
8. The frontend displays the generated answer and source references.

## 📁 Project Structure

```text
pdf-rag-application/
│
├── backend/
│   ├── src/
│   │   └── backend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .env.example
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── package.json
│   └── package-lock.json
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## ⚙️ Run Locally

### Prerequisites

- Python 3.13+
- uv
- Node.js and npm
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/priyankguptaa/rag-pdf-assistant.git
cd pdf-rag-application
```

### 2. Configure the backend

Create `backend/.env`:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Install backend dependencies:

```bash
cd backend
uv sync
```

Start the backend:

```bash
uv run uvicorn backend.main:app --reload
```

Backend API: http://localhost:8000

API documentation: http://localhost:8000/docs

### 3. Configure the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## 🐳 Run Using Docker

Make sure Docker Desktop is running.

From the project root:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

Stop containers:

```bash
docker compose down
```

Stop containers without removing persistent data volumes:

```bash
docker compose down
```

## 📦 Docker Hub Images

The application images are published on Docker Hub.

**Backend**

`priyankgupta01/pdf-rag-backend:latest`

https://hub.docker.com/r/priyankgupta01/pdf-rag-backend

**Frontend**

`priyankgupta01/pdf-rag-frontend:latest`

https://hub.docker.com/r/priyankgupta01/pdf-rag-frontend

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Google Gemini API key |

Never commit your actual `.env` file or API keys to GitHub.

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Building REST APIs using FastAPI.
- Implementing document-based RAG pipelines.
- Working with embeddings and vector databases.
- Integrating Google Gemini models.
- Building AI workflows using LangGraph.
- Connecting React frontend with Python backend.
- Containerizing multi-service applications using Docker.
- Managing persistent data using Docker volumes.
- Publishing Docker images to Docker Hub.

## 👨‍💻 Author

**Priyank Gupta**

GitHub: https://github.com/priyankguptaa

Docker Hub: https://hub.docker.com/u/priyankgupta01
