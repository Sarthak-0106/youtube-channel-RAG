# 🎥 YouTube Channel RAG (Searchable Knowledge Base)

Turn any YouTube channel into a **searchable knowledge base**.
Ask questions across hundreds of videos without watching them.

---

## 🚀 Features

* 📺 Ingest entire YouTube channels
* 🧠 Convert videos into searchable knowledge
* 🔍 Semantic search across multiple videos
* 🤖 Ask questions and get contextual answers
* 💾 Persistent vector database (Chroma)
* ⚡ FastAPI backend for easy interaction

---

## 🧠 How It Works

```
YouTube Channel
     ↓
Fetch Videos (yt-dlp)
     ↓
Extract Transcripts
     ↓
Chunk Text
     ↓
Generate Embeddings
     ↓
Store in Chroma DB
     ↓
User Query → Retrieve → LLM Answer
```

---

## 🏗️ Tech Stack

* **Backend:** FastAPI
* **LLM:** OpenAI / HuggingFace (via LangChain)
* **Embeddings:** sentence-transformers
* **Vector DB:** Chroma
* **YouTube Processing:** yt-dlp, youtube-transcript-api

---

## 📁 Project Structure

```
youtube-channel-rag/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── ingestion/
│   ├── vectorstore/
│   ├── retrieval/
│   ├── llm/
│   └── utils/
│
├── data/
├── .env
└── requirements.txt
```

---

## ⚙️ Setup

### 1. Clone the repo

```bash
git clone https://github.com/your-username/youtube-channel-rag.git
cd youtube-channel-rag
```

---

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup environment variables

Create `.env` file:

```
HF_TOKEN=your_huggingface_token

```

---

## ▶️ Run the Server

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## 📺 Ingest a YouTube Channel

Use the `/ingest` endpoint:

```
/ingest?channel_url=https://www.youtube.com/@channel_name/videos
```

⚠️ Important: Always use `/videos` in the URL.

---

## ❓ Ask Questions

Use the `/ask` endpoint:

```
/ask?question=What does this channel say about APIs?
```

---

## 🧪 Example Queries

* “Explain machine learning concepts from this channel”
* “What are best practices for backend development?”
* “Summarize videos related to Docker”

---

## ⚠️ Limitations

* Some videos may not have transcripts
* YouTube API restrictions
* Large channels may take time to ingest

---

## 🧠 Key Learning

This project highlights:

> Building a real-world RAG system is more about **data ingestion and cleaning** than just LLMs.

---

## 🤝 Contributing

Pull requests are welcome!

---

