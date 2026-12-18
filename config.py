import ollama

from langchain_ollama import ChatOllama
from pathlib import Path

PASTA_HISTORICO_CHATS = Path.home() / "Documents" / "minha-ia" / "historico_chats" 
PASTA_HISTORICO_CHATS.mkdir(parents=True, exist_ok=True)
MODELO_PADRAO = "llama3.2:3b"
CONTEXTO_PADRAO = 32768
NOME_ASSISTENTE = "Assistente Local"

def trocar_modelo(info_modelo):
    novo_modelo = escolher_modelo(info_modelo)
    if(novo_modelo is None or novo_modelo == info_modelo.get("nome_modelo")):
        return info_modelo

    try:
        nova_info_modelo = carregar_modelo(novo_modelo)
    except Exception as erro:
        print(f"ERRO: {erro}")
        return info_modelo

    modelo_descarregado = descarregar_modelo(info_modelo)
    if not modelo_descarregado:
        return info_modelo

    return nova_info_modelo

def escolher_modelo(info_modelo):
    try:
        MODELOS = [modelo.model for modelo in ollama.list().models]
    except Exception as erro:
        print(f"Não foi possível consultar os modelos. ERRO: {erro}")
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

def carregar_modelo(novo_modelo: str = MODELO_PADRAO):
    
    model = ChatOllama(
        model=novo_modelo,
        temperature=0.7,
        client_kwargs={"timeout": 300},
        num_ctx=CONTEXTO_PADRAO
    )
    
    info_modelo = {
        "model": model,
        "nome_modelo": novo_modelo
    }

    return info_modelo

def descarregar_modelo(info_modelo):
    try:
        ollama.generate(model=info_modelo.get("nome_modelo"), prompt="", keep_alive=0)
        modelos_carregados = [modelo.model for modelo in ollama.ps().models]
        if info_modelo.get("nome_modelo") in modelos_carregados:
            print("O modelo anterior ainda não foi descarregado.")
            return False
    except Exception as erro:
        print(f"O modelo não pôde ser descarregado. ERRO: {erro}")
        return False
    return True
