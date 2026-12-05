import ollama
import platform

from langchain_ollama import ChatOllama
from pathlib import Path

PASTA_HISTORICO_CHATS = Path("historico_chats")
PASTA_HISTORICO_CHATS.mkdir(parents=True, exist_ok=True)
MODELO_PADRAO = "huihui_ai/qwen3.5-abliterated:4b"

sistema = platform.platform()

def trocar_modelo(info_modelo):
    novo_modelo = escolher_modelo(info_modelo)
    if(novo_modelo == None):
        return info_modelo
    
    descarregar_modelo(info_modelo)

    info_modelo = carregar_modelo(novo_modelo)

    return info_modelo

def escolher_modelo(info_modelo):
    try:
        MODELOS = [modelo.model for modelo in ollama.list().models]
    except Exception:
        print("O ollama parece não estar rodando no seu computador.")
        return
    if(len(MODELOS) == 0):
        print("Não há modelos baixados no computador.")
        return
    
    for i in range(len(MODELOS)):
        print(f"{i+1} - {MODELOS[i]}")

    try:
        indice_novo_modelo = int(input(f'Novo modelo (0 - Manter o modelo atual "{info_modelo.get("nome_modelo")}"): '))
    except ValueError:
        print("Digite apenas um número.")
        return
    
    if(indice_novo_modelo < 0 or indice_novo_modelo > len(MODELOS)):
        print("Opção inválida.")
        return
    elif(indice_novo_modelo == 0):
        return
    else:
        novo_modelo = MODELOS[indice_novo_modelo - 1]

    return novo_modelo

def carregar_modelo(novo_modelo = None):
    if(novo_modelo is None):
        modelo_atual = MODELO_PADRAO
    else:
        modelo_atual = novo_modelo
    
    if("windows" in sistema.lower()):
        tamanho_contexto = 32768
    elif("android" in sistema.lower()):
        tamanho_contexto = 4096
    else:
        tamanho_contexto = 4096
    
    model = ChatOllama(
        model=modelo_atual,
        temperature=0.7,
        timeout=30,
        max_retries=6,
        num_ctx=tamanho_contexto,
    )
    
    info_modelo = {
        "model": model,
        "nome_modelo": modelo_atual
    }

    return info_modelo

def descarregar_modelo(info_modelo):
    try:
        ollama.generate(model=info_modelo.get("nome_modelo"), prompt="", keep_alive=0)
    except Exception:
        print("O modelo não pôde ser descarregado.")
    return
