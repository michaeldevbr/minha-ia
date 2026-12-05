from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from config import PASTA_HISTORICO_CHATS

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
                linhas.append(f"Luna: {linha.content}")

    nome_arquivo = (
        f"historico_chat_{datetime.now():%Y-%m-%d_%H-%M-%S}.txt"
    )

    arquivo = PASTA_HISTORICO_CHATS / nome_arquivo
    arquivo.write_text("\n\n".join(linhas), encoding="utf-8")

    print(f"Chat salvo em {arquivo}")
    print("Luna: Bye bye!")
    return
