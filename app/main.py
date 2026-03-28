from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.ingestion.youtube_fetcher import get_channel_videos
from app.ingestion.transcript_fetcher import get_transcript
from app.ingestion.chunker import chunk_text
from app.vectorstore.db import create_vector_store, load_db
from app.retrieval.retriever import get_retriever
from app.llm.chain import get_chain

db = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global db

    try:
        db = load_db()
        print("✅ Loaded existing DB")
    except Exception as e:
        print("⚠️ No existing DB found", e)

    yield

    print("🛑 Shutting down...")

app = FastAPI(lifespan=lifespan)


@app.get("/ingest")
def ingest(channel_url: str):
    global db

    videos = get_channel_videos(channel_url)
    all_docs = []

    for video in videos:

        transcript = get_transcript(video["video_id"])

        if not transcript:
            continue

        docs = chunk_text(
            transcript["text"],
            metadata={
                "title": video["title"],
                "url": video["url"],
                "video_id": video["video_id"]
            }
        )

        all_docs.extend(docs)

    # IMPORTANT FIX
    if not all_docs:
        return {"error": "No transcripts found. Cannot build knowledge base."}

    create_vector_store(all_docs)
    db = load_db()

    return {"status": "ingested", "videos": len(videos)}


@app.get("/ask")
def ask(question: str):
    global db

    if db is None:
        return {"error": "Database not initialized. Please run /ingest first."}

    retriever = get_retriever(db)
    docs = retriever.invoke(question)

    context = "\n\n".join([d.page_content for d in docs])

    chain = get_chain()

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return {"answer": response.content}