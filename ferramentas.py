from langchain_core.tools import tool
from pathlib import Path
from typing import Literal

import subprocess
import platform

@tool
def informacoes_sistema(
    tipo: Literal["pwd", "memoria_ram", "armazenamento", "usuario"]
) -> str:
    """Mostra o diretório atual, memória RAM, armazenamento e usuário do sistema."""

    comandos = {
        "pwd": ["pwd"],
        "memoria_ram": ["free", "-h"],
        "armazenamento": ["df", "-h", str(Path.home())],
        "usuario": ["whoami"]
    }

    return subprocess.run(
        comandos[tipo], 
        capture_output=True, 
        text=True,
        check=True,
        timeout=5
        ).stdout.strip()

@tool
def procurar_caminho(nome: str, diretorio: str = str(Path.home()), limite: int = 20) -> str:
    """Procura um arquivo ou pasta."""
    arquivos = []
    diretorio = Path(diretorio).expanduser()

    if limite <= 0:
        limite = 20
    elif limite > 100:
        limite = 100

    if not diretorio.is_dir():
        return "Diretório errado ou inexistente."

    nome = nome.strip()
    if not nome:
        return "Informe um nome válido para o arquivo ou pasta."
    
    pesquisa = diretorio.rglob(f"*{nome}*", case_sensitive=False)
    for arquivo in pesquisa:
        arquivos.append(arquivo)
        if len(arquivos) >= limite:
            break
    if not arquivos:
        return "Nenhum arquivo encontrado."
    return "\n".join(str(arquivo) for arquivo in arquivos)

@tool
def ler_arquivo(arquivo: str, limite_caracteres: int = 4000) -> str:
    """Lê o conteúdo de um arquivo de texto pelo seu caminho absoluto."""
    caminho = Path(arquivo).expanduser()

    if limite_caracteres <= 0:
        limite_caracteres = 4000
    elif limite_caracteres > 8000:
        limite_caracteres = 8000

    try:
        with open(caminho, "r", encoding="utf-8") as conteudo:
            texto = conteudo.read(limite_caracteres + 1)

            if len(texto) > limite_caracteres:
                return texto[:limite_caracteres] + "\n\nLimite de caracteres atingido. Conteúdo truncado."

            return texto

    except FileNotFoundError:
        return "Arquivo não encontrado."
    except IsADirectoryError:
        return "O caminho é um diretório, não um arquivo."
    except PermissionError:
        return "Permissão negada."
    except UnicodeDecodeError:
        return "O arquivo não é um texto UTF-8."

ferramentas = [
    procurar_caminho,
    ler_arquivo,
    informacoes_sistema
]

registro_de_ferramentas = {
    ferramenta.name: ferramenta
    for ferramenta in ferramentas
}