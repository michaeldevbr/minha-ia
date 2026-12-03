from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from ferramentas import ferramentas, registro_de_ferramentas 
from personalidade import PERSONALIDADE
from config import model
from memoria import salvar_memoria

historico = [
    SystemMessage(content=PERSONALIDADE),
]

modelo_com_ferramentas = model.bind_tools(ferramentas)

def conversa():
    while True:
        mensagem = input("Você: ").strip()

        if(mensagem.lower() == "/sair"):
            salvar_memoria(historico)
            return

        if not mensagem:
            continue

        historico.append(HumanMessage(content=mensagem))
        resposta = modelo_com_ferramentas.invoke(historico)
        historico.append(resposta)

        quantidade_de_ciclos = 0
        limite_de_ciclos = 5

        while resposta.tool_calls and quantidade_de_ciclos < limite_de_ciclos:

            for chamada in resposta.tool_calls:
                nome_ferramenta = chamada["name"]
                argumentos_ferramenta = chamada["args"]
                id_ferramenta = chamada["id"]

                ferramenta = registro_de_ferramentas.get(nome_ferramenta)

                if ferramenta is None:
                    resultado = (
                        f"Erro: a ferramenta '{nome_ferramenta}' "
                        "não está disponível ou não existe."
                    )
                else:
                    try:
                        resultado = ferramenta.invoke(argumentos_ferramenta)
                    except Exception as erro:
                        resultado = (
                            f"Falha na execução da ferramenta "
                            f"'{nome_ferramenta}'. Motivo: {erro}"
                        )

                historico.append(
                    ToolMessage(
                        content=str(resultado),
                        tool_call_id=id_ferramenta
                    )
                )

            quantidade_de_ciclos += 1

            resposta = modelo_com_ferramentas.invoke(historico)
            historico.append(resposta)

        if resposta.tool_calls:
            for chamada_pendente in resposta.tool_calls:
                historico.append(
                    ToolMessage(
                        content="Execução interrompida: limite de ciclos atingido.",
                        tool_call_id=chamada_pendente["id"]
                    )
                )
            print("Luna: Atingi o limite de chamadas de ferramentas.")
        else:
            print(f"Luna: {resposta.content}\n")
