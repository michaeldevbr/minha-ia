from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from config import PASTA_HISTORICO_CHATS, NOME_ASSISTENTE

from datetime import datetime

def salvar_memoria(historico):
    linhas = []

    for linha in historico:
        if isinstance(linha, SystemMessage):
            continue
        elif isinstance(linha, HumanMessage):
            linhas.append(f"Você: {linha.content}")
        elif isinstance(linha, AIMessage):
            if(linha.content is None or linha.content == "" or linha.tool_calls):
                continue
            else:
                linhas.append(f"{NOME_ASSISTENTE}: {linha.content}")
    if not linhas:
        print(f"{NOME_ASSISTENTE}: Bye bye!")
        return
    nome_arquivo = (
        f"historico_chat_{datetime.now():%Y-%m-%d_%H-%M-%S_%f}.txt"
    )

    arquivo = PASTA_HISTORICO_CHATS / nome_arquivo
    try:
        arquivo.write_text("\n\n".join(linhas), encoding="utf-8")
    except OSError as erro:
        print(f"[ERRO] {type(erro).__name__}: {erro}")
        return

    print(f"Chat salvo em {arquivo}")
    print(f"{NOME_ASSISTENTE}: Bye bye!")
    return
