from langchain_ollama import ChatOllama
from pathlib import Path

PASTA_HISTORICO_CHATS = Path("historico_chats")
PASTA_HISTORICO_CHATS.mkdir(parents=True, exist_ok=True)

model = ChatOllama(
    model="llama3.2:3b",
    temperature=0.7,
    timeout=30,
    max_retries=6,
    num_ctx=32768,
)