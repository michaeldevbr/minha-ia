from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from ferramentas import ferramentas, registro_de_ferramentas 
from personalidade import PERSONALIDADE
from config import carregar_modelo, trocar_modelo, NOME_ASSISTENTE
from memoria import salvar_memoria

DEBUG = False
MENSAGEM_ERRO = "Houve um problema ao enviar a mensagem. Por favor, tente novamente."

def conversa():
    historico = [
        SystemMessage(content=PERSONALIDADE),
    ]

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

            inicio_do_turno = len(historico)
            historico.append(HumanMessage(content=mensagem))
            try:
                resposta = modelo_com_ferramentas.invoke(historico)
            except Exception as erro:
                print(f"[ERRO] {type(erro).__name__}: {erro}")
                print(MENSAGEM_ERRO)
                del historico[inicio_do_turno:] # Remove do histórico as mensagens de erro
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
                    if DEBUG:
                        print(f"\n[DEBUG] Ciclo: {quantidade_de_ciclos + 1}")
                        print(f"[DEBUG] Ferramenta: {nome_ferramenta}")
                        print(f"[DEBUG] Argumentos: {argumentos_ferramenta}")
                        print(f"[DEBUG] Resultado: {resultado}\n")
                    historico.append(
                        ToolMessage(
                            content=str(resultado),
                            tool_call_id=id_ferramenta
                        )
                    )

                quantidade_de_ciclos += 1

                try:
                    resposta = modelo_com_ferramentas.invoke(historico)
                except Exception as erro:
                    print(f"[ERRO] {type(erro).__name__}: {erro}")
                    print(MENSAGEM_ERRO)
                    erro_na_ferramenta = True
                    del historico[inicio_do_turno:]
                    break
                historico.append(resposta)

            if not erro_na_ferramenta:
                if resposta.tool_calls:
                    for chamada_pendente in resposta.tool_calls:
                        historico.append(
                            ToolMessage(
                                content="Execução interrompida: limite de ciclos atingido.",
                                tool_call_id=chamada_pendente["id"]
                            )
                        )
                    print(f"{NOME_ASSISTENTE}: Atingi o limite de ciclos de ferramentas.\n")
                else:
                    if not resposta.content.strip():
                        del historico[inicio_do_turno:]
                        print(MENSAGEM_ERRO)
                        continue
                    print(f"{NOME_ASSISTENTE}: {resposta.content}\n")
    except KeyboardInterrupt:
        salvar_memoria(historico)
