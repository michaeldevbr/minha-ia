from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from ferramentas import ferramentas, registro_de_ferramentas 
from personalidade import PERSONALIDADE
from config import carregar_modelo, trocar_modelo
from memoria import salvar_memoria

mensagem_erro = "Houve um problema ao enviar a mensagem. Por favor, tente novamente."

historico = [
    SystemMessage(content=PERSONALIDADE),
]

def conversa():
    info_modelo = carregar_modelo()

    modelo_com_ferramentas = info_modelo.get("model").bind_tools(ferramentas)

    try:
        while True:
            mensagem = input("Você: ").strip()

            if(mensagem.lower() == "/sair"):
                salvar_memoria(historico)
                return
            elif(mensagem.lower() == "/modelo"):
                info_modelo = trocar_modelo(info_modelo)
                modelo_com_ferramentas = info_modelo.get("model").bind_tools(ferramentas)
                continue

            if not mensagem:
                continue

            historico.append(HumanMessage(content=mensagem))
            try:
                resposta = modelo_com_ferramentas.invoke(historico)
            except Exception:
                print(mensagem_erro)
                historico.pop()
                continue
            historico.append(resposta)

            quantidade_de_ciclos = 0
            limite_de_ciclos = 5

            erro_na_ferramenta = False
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

                try:
                    resposta = modelo_com_ferramentas.invoke(historico)
                except Exception:
                    print(mensagem_erro)
                    erro_na_ferramenta = True
                    break
                historico.append(resposta)

            if(erro_na_ferramenta == False):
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
    except KeyboardInterrupt:
        salvar_memoria(historico)
