# 🛍️ E-commerce FAQ Chatbot — Hybrid RAG with Groq AI

An intelligent customer support chatbot that uses **Hybrid Retrieval-Augmented Generation (RAG)**. This project demonstrates modern AI engineering by combining keyword matching and semantic search to provide accurate, context-aware answers for e-commerce stores.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi)
![Groq](https://img.shields.io/badge/Groq-Llama_3.3_70B-orange)
![React](https://img.shields.io/badge/React-18-blue?logo=react)

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────────────────────────────────┐
│         Hybrid Retrieval            │
│  ┌──────────┐   ┌────────────────┐  │
│  │  BM25    │   │ TF-IDF Semantic│  │
│  │ (Keyword)│   │   (Meaning)    │  │
│  │  40%     │   │   60%          │  │
│  └────┬─────┘   └───────┬────────┘  │
│       └────────┬────────┘           │
│           Score Fusion              │
│         (Normalized Hybrid)         │
└──────────────┬──────────────────────┘
               │ Top-K FAQ Chunks
               ▼
┌──────────────────────────────────────┐
│     Groq LLM (Llama 3.3 70B)       │
│  Context + Query → AI Response      │
└──────────────────────────────────────┘
               │
               ▼
         User Response
    (with source citations)
```

## ✨ Features

- **Hybrid Search Engine**: Combines BM25 sparse search with TF-IDF cosine similarity. Optimized for Python 3.14+ with zero heavy dependencies (no PyTorch/FAISS required).
- **Groq Llama 3.3 70B**: Uses the latest state-of-the-art model for lightning-fast, high-quality responses.
- **Rich Knowledge Base**: 35+ FAQ entries covering Shipping, Returns, Payments, and more.
- **Premium Frontend**: Integrated React + Framer Motion dashboard with glassmorphism and real-time performance metrics.
- **Source Transparency**: Shows exactly which FAQ category was used to generate the answer.

## 📁 Project Structure

```
ecommerce-faq-chatbot/
├── backend/
│   ├── main.py              # FastAPI server (API + Static serving)
│   ├── rag_engine.py         # Hybrid Search logic (BM25 + TF-IDF)
│   ├── groq_client.py        # Groq SDK integration
│   ├── knowledge_base.py     # FAQ data & categories
│   ├── requirements.txt      # Backend dependencies
│   └── .env                  # API Keys (not in git)
├── frontend/
│   ├── index.html            # Main UI (React + Framer Motion)
│   └── styles.css            # Premium Dark Theme CSS
├── .gitignore                # Git exclusion rules
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd ecommerce-faq-chatbot
```

### 2. Set up Backend
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 3. Configure Groq API Key
Create a `.env` file in the `backend/` folder:
```env
GROQ_API_KEY=your_api_key_here
```
> Get your free key at [console.groq.com](https://console.groq.com).

### 4. Run the Project
```bash
cd backend
uvicorn main:app --reload --port 8000
```

Open **http://localhost:8000** in your browser.

## 🧠 Technical Details

- **Retrieval Logic**: Both BM25 and TF-IDF scores are min-max normalized before being combined. This ensures that keyword matches and semantic meaning are balanced correctly.
- **LLM Prompting**: Uses a strictly controlled system prompt to ensure the AI only answers based on the provided FAQ context, preventing "hallucinations."

## 📝 License
MIT
