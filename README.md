# trilha-ccaf

Projeto da trilha "Rumo à CCA-F: arquitetando com Claude", do canal.

Ele parte do servidor de tarefas construído na trilha de MCP (playlist
"Um Claude Pra Chamar de Seu") e evolui a cada aula. Cada passo de cada aula
é uma branch, com o número da aula no nome:

| Branch | Aula | O que entra |
| --- | --- | --- |
| `aula-00-ponto-de-partida` | 0 | O servidor de tarefas, como terminou a trilha de MCP |
| `aula-01a-prompt-vago` | 1 | Um pedido vira tarefa, com um system prompt vago |
| `aula-01b-prompt-especificacao` | 1 | O system prompt reescrito como especificação |
| `aula-01c-testando-o-prompt` | 1 | Casos de teste e placar para o prompt |
| `aula-02a-exemplos` | 2 | Exemplos no prompt (few-shot) e medição de tokens |
| `aula-02b-raciocinio` | 2 | Raciocínio (thinking) ligado e desligado, em datas difíceis |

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

## Aula 1, passo A: um system prompt vago

`interpretar.py` recebe um pedido em português e pede ao Claude para
transformá-lo numa tarefa, com um system prompt vago.

```
python interpretar.py "pagar a conta de luz sexta"
```

Rode o mesmo pedido três vezes e compare as respostas. O formato muda a cada
vez, e um programa não consegue usar o que voltou.

## Aula 1, passo B: o system prompt como especificação

`interpretar.py` agora tem um system prompt escrito como especificação:
papel, contexto, formato da resposta, regras (com o motivo de cada uma) e o
que fazer quando não dá. A função `ler_resposta` confere se a resposta
seguiu o formato e, se ela for uma tarefa, a função `gravar` grava o título
e o prazo no servidor MCP de tarefas (`servidor.py`, por stdio). Quem chama
a ferramenta é o programa, e não o Claude: o Claude só interpreta o pedido.

```
python interpretar.py "pagar a conta de luz sexta"
python interpretar.py "comprar pão e pagar o boleto"
python interpretar.py "qual é a capital da França?"
python cliente.py listar
```

O servidor de tarefas ganhou um prazo em cada tarefa (data AAAA-MM-DD ou
`SEM_PRAZO`). Tarefas gravadas antes ficam com `SEM_PRAZO`.

## Aula 1, passo C: testando o prompt

`testar_prompt.py` roda 7 casos de teste, 3 vezes cada, e dá um placar de
quantas respostas seguiram a especificação. Compare os dois prompts:

```
python testar_prompt.py vago
python testar_prompt.py especificacao
```

Cada execução faz 21 chamadas à API.

## Aula 2, passo A: exemplos no prompt (few-shot)

O system prompt ganhou cinco exemplos, dentro da tag `<exemplos>`. Eles
ensinam o que é difícil de dizer só com regras: o jeito do título (sem "me
lembra de", sem a data, "para" em vez de "pro") e as respostas de
`ESCLARECER` e `FORA_DO_ESCOPO`.

`testar_prompt.py` tem agora 11 casos (os 7 da aula 1 e 4 que conferem o
título) e mostra os tokens gastos e o custo estimado. Compare:

```
python testar_prompt.py especificacao
python testar_prompt.py exemplos
```

Cada execução faz 33 chamadas à API. Repare que os exemplos aumentam os
tokens de ENTRADA de toda chamada.

## Aula 2, passo B: raciocínio (thinking) e quanto ele custa

Nos modelos atuais, o "pensar passo a passo" vem embutido: é o thinking
adaptativo, ligado por padrão. `chamar_claude` ganhou o parâmetro `pensar`:
com `True`, o thinking adaptativo; com `False`, nenhum raciocínio antes da
resposta (`thinking: {"type": "between_tools"}`).

O system prompt ganhou regras para datas (semana, dia útil, mês que vem), e
`testar_datas.py` roda 5 pedidos de data difícil com e sem raciocínio:

```
python testar_datas.py sem_pensar
python testar_datas.py pensando
```

Cada execução faz 15 chamadas à API. Compare o placar e os tokens de
raciocínio: eles são cobrados como tokens de saída.
