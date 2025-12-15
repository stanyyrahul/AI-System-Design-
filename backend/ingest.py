
from utils import embed_and_store

def ingest_text(text):
    embed_and_store(text, source="text")

def ingest_audio(file):
    # Placeholder transcription
    transcript = "This is a dummy transcription"
    embed_and_store(transcript, source="audio")
