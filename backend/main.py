
from fastapi import FastAPI, UploadFile
from ingest import ingest_text, ingest_audio
from qa import answer_query

app = FastAPI()

@app.post("/ingest/text")
async def ingest_plain(text: str):
    ingest_text(text)
    return {"status": "text ingested"}

@app.post("/ingest/audio")
async def ingest_audio_file(file: UploadFile):
    ingest_audio(file)
    return {"status": "audio ingested"}

@app.get("/ask")
async def ask(q: str):
    return {"answer": answer_query(q)}
