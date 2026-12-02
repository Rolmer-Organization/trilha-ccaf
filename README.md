# trilha-ccaf

Projeto da trilha "Rumo à CCA-F: arquitetando com Claude", do canal.

Ele parte do servidor de tarefas construído na trilha de MCP (playlist
"Um Claude Pra Chamar de Seu") e evolui a cada aula. Cada passo de cada aula
é uma branch, com o número da aula no nome:

| Branch | Aula | O que entra |
| --- | --- | --- |
| `aula-00-ponto-de-partida` | 0 | O servidor de tarefas, como terminou a trilha de MCP |

Para ir a um passo: `git checkout aula-01a-prompt-vago`

A branch `main` sempre aponta para o passo mais recente.

## Preparando o ambiente

Requisito: Python 3.10 ou mais novo.

Windows (PowerShell):

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "sua-chave"
```

Linux e macOS:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sua-chave"
```

A chave é criada no Claude Console. O uso da API é cobrado à parte da
assinatura do Claude. O modelo padrão é `claude-sonnet-5-5`; para trocar,
defina a variável `MODELO_CLAUDE`.

## Aula 0: ponto de partida

Os arquivos da trilha de MCP continuam aqui: `servidor.py` (servidor de
tarefas), `cliente.py`, `chat.py` e os exemplos das primeiras etapas.
O README da trilha de MCP explica cada um.
