# Minha IA

**Versão: 1.0.0**

Assistente de Inteligência Artificial Própria em Python

Esse assistente é capaz de construir uma conversação com modelos de linguagem locais através do Ollama. Nesta versão o nome, a personalidade e o contexto podem ser alterados diretamente no código. O histórico de conversa é salvo em um arquivo gerado ao sair do chat, quando passado o comando `/sair` ou pela intervenção do teclado com Ctrl + C e é salvo no diretório `~/Documents/minha-ia/historico_chats/`, contendo a data e a hora em que foi salvo como título do arquivo.

Com o comando `/modelo` o usuário recebe uma lista dos modelos de LLM que sua máquina tem. Escolha um informando o número da opção. Se não houver nenhum modelo listado, é necessário fazer a instalação de um modelo. A eficiência e qualidade do assistente dependem do modelo utilizado. Modelos menores tendem a ser mais imprecisos e ter um raciocínio limitado. Analise a capacidade da sua máquina e decida qual o melhor modelo para ela.

## Modelos Recomendados: 

### Modelo Leve: llama3.2:3b
- Motivo: esse modelo é suportado por máquinas mais fracas e suporta chamadas de ferramentas, mas pode apresentar inconsistências. Também tem um raciocínio bom o suficiente para uma máquina fraca.
- Instalação: no terminal, rode: `ollama pull llama3.2:3b`

### Modelo Intermediário: qwen3.5:9b
- Motivo: modelos de mais de 8 bilhões de parâmetros tendem a ter uma qualidade muito superior aos modelos pequenos, menor taxa de erro e maior capacidade de raciocínio, no entanto o desempenho depende do hardware da máquina.
- Instalação: no terminal, rode: `ollama pull qwen3.5:9b`

### Modelos Avançados: conforme a capacidade do hardware disponível
- Motivo: o limite é a capacidade da sua máquina e a sua necessidade. Com o comando `/modelo` o usuário pode alternar entre modelos, diminuindo a necessidade de ter um único modelo para todas as necessidades.
- Instalação: no terminal, rode: `ollama pull nome-do-modelo`

## Tecnologias Utilizadas

- Python (código)
- LangChain (biblioteca)
- Ollama (orquestrador de modelos de LLM)

## Requisitos

- Sistema Operacional: WSL com Ubuntu (ambiente validado)
- Python: 3.14.4 (versão utilizada, não é requisito mínimo)
- Ollama: instalado e em execução
- Modelo de LLM: no mínimo um modelo com capacidade de chamada de ferramentas (tool calling/function calling)

## Instalação

1. Clone o repositório: `git clone https://github.com/michaeldevbr/minha-ia`
2. Acesse o diretório: `cd ~/minha-ia/`
3. Criar ambiente virtual python: `python3 -m venv assistentevm`
4. Entrar no ambiente virtual criado: `source assistentevm/bin/activate`
5. Instalar as dependências: `pip install -r requirements.txt`
6. Baixar um modelo de LLM (padrão: llama3.2:3b): `ollama pull llama3.2:3b`

## Execução

Para iniciar o assistente, acesse o diretório onde ele está localizado e utilize o comando `python3 main.py` com o ambiente virtual ativo para ter acesso às dependências.

### Comandos

- **`/sair`**: encerra a sessão e salva a conversa
- **`/modelo`**: lista os modelos de LLM instalados na máquina. Permite trocar o modelo atual ou mantê-lo
- **`Ctrl + C`**: caso o programa encerre abruptamente por meio de uma interrupção do teclado, a conversa ainda será salva. Conversas vazias, que não têm nenhuma mensagem, não serão salvas

## Limitações Confirmadas

- O único sistema validado é o WSL com Ubuntu. É possível que uma distribuição linux ou uma distribuição wsl diferente possam funcionar também.
- Ainda não há gerenciamento automático de contexto.
- Não é possível retomar sessões antigas, apenas salvá-las.
- A personalização ainda é feita diretamente no código.
- A precisão das chamadas de ferramentas depende do modelo utilizado e não é garantida.

## Planejamento

### Versão: 1.1.0

- Reorganização e modularização do código

### Versão: 2.0.0

- Personalizações dinâmicas (não será mais necessário editar o código)
- Armazenamento persistente das configurações do usuário
- Gerenciamento automático da janela de contexto

As novas funcionalidades estão em planejamento, podendo ser implementadas apenas em versões futuras