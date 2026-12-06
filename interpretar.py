"""Aula 1, passo A: um system prompt vago.

Este programa recebe um pedido em português ("pagar a conta de luz sexta")
e pede ao Claude para transformá-lo numa tarefa.

O system prompt aqui é de propósito VAGO, do jeito que muita gente escreve.
Rode o mesmo pedido algumas vezes e repare: o formato da resposta muda,
o Claude puxa conversa, e o nosso programa não tem como usar a resposta.
Por isso, neste passo, nada é gravado no servidor de tarefas (servidor.py).

Antes de rodar, defina a variável de ambiente ANTHROPIC_API_KEY.

Uso:
    python interpretar.py "pagar a conta de luz sexta"
"""

import os
import sys

from anthropic import Anthropic

# Modelo usado na trilha. Para trocar, defina a variável MODELO_CLAUDE.
MODELO = os.environ.get("MODELO_CLAUDE", "claude-sonnet-5-5")

# O system prompt vago: diz quem o Claude é, mas não diz o que entregar.
SISTEMA = "Você é um assistente de tarefas. Ajude o usuário com o pedido dele."


def interpretar(pedido: str) -> str:
    """Manda o pedido ao Claude e devolve o texto da resposta."""
    cliente = Anthropic()  # lê a chave de ANTHROPIC_API_KEY sozinho
    resposta = cliente.messages.create(
        model=MODELO,
        max_tokens=2000,  # inclui os tokens do raciocínio (thinking), não só a resposta
        system=SISTEMA,  # o system prompt vai aqui, separado da conversa
        messages=[{"role": "user", "content": pedido}],
    )
    # A resposta é uma lista de blocos. Com thinking ligado (o padrão neste
    # modelo), o primeiro bloco é o raciocínio; o texto vem depois.
    return "".join(bloco.text for bloco in resposta.content if bloco.type == "text")


if __name__ == "__main__":
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Defina a variável de ambiente ANTHROPIC_API_KEY antes de rodar.")
        sys.exit(1)

    pedido = " ".join(sys.argv[1:]) or input("Pedido: ")
    print(interpretar(pedido))

    # O objetivo do programa é gravar a tarefa no nosso servidor MCP de
    # tarefas. Mas onde, nessa resposta, estão o título e o prazo? Não há
    # como saber, então o programa não grava nada. O passo B resolve isso.
    print("\n---\nNada foi gravado no servidor de tarefas: o programa não sabe "
          "onde estão o título e o prazo nessa resposta.")
