from langchain_core.tools import tool

@tool
def multiplicar(a: float, b: float) -> float:
    """Multiplica dois números."""
    return a * b


@tool
def somar(a: float, b: float) -> float:
    """Soma dois números."""
    return a + b

ferramentas = [
    multiplicar, 
    somar
]

registro_de_ferramentas = {
    ferramenta.name: ferramenta
    for ferramenta in ferramentas
}