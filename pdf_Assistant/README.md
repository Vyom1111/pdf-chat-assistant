# 📄 PDF Chat Assistant with FastAPI

An intelligent assistant that lets you **chat with any PDF** using local embeddings and a vector database. Upload or link a PDF, and ask questions based solely on its content.

Built with:
- ✅ FastAPI + Uvicorn
- ✅ Sentence Transformers (for embeddings)
- ✅ pgvector (PostgreSQL extension for vector DB)
- ✅ Phidata AI Assistant Framework

---

## 🚀 Features

- 🧠 Ask questions based only on uploaded or linked PDF
- 🔍 Uses local `sentence-transformers` (no OpenAI quota required)
- 💬 Interactive chat session per PDF
- 🔗 Supports both **file upload** and **URL-based PDFs**
- ⚡ Fast and lightweight API

---

## 🛠️ Tech Stack

| Layer           | Tool                      |
|----------------|---------------------------|
| API Backend     | FastAPI                   |
| Web Server      | Uvicorn                   |
| Vector DB       | PostgreSQL + pgvector     |
| Embedding       | `BAAI/bge-base-en` via Sentence Transformers |
| Knowledge Engine| PhiData                   |

---

## 📦 Requirements

```bash
pip install -r requirements.txt
