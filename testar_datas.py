"""Aula 2, passo B: datas difíceis, com e sem raciocínio.

Cinco pedidos em que o prazo exige conta em vários passos. O mesmo
prompt (especificação + exemplos) roda duas vezes:

    python testar_datas.py sem_pensar     (sem raciocínio antes da resposta)
    python testar_datas.py pensando       (thinking adaptativo, o padrão)

Compare o placar E os tokens. Raciocínio só vale a pena quando melhora o
acerto o bastante para pagar o que custa a mais.

Atenção: cada caso é uma chamada à API, e a API é cobrada.
Com 5 casos e 3 repetições, são 15 chamadas por execução.
"""

import os
import sys
from calendar import monthrange
from datetime import date, timedelta

from interpretar import montar_sistema
from testar_prompt import rodar


def mes_seguinte(hoje: date) -> tuple[int, int]:
    """(ano, mês) do mês que vem. Dezembro vira janeiro do ano seguinte."""
    if hoje.month == 12:
        return hoje.year + 1, 1
    return hoje.year, hoje.month + 1


def ultimo_dia_util(ano: int, mes: int) -> date:
    """Último dia de segunda a sexta do mês (sem contar feriados)."""
    dia = date(ano, mes, monthrange(ano, mes)[1])  # último dia do mês
    while dia.weekday() >= 5:                       # 5 = sábado, 6 = domingo
        dia -= timedelta(days=1)
    return dia


def primeira_segunda(ano: int, mes: int) -> date:
    """Primeira segunda-feira do mês."""
    dia = date(ano, mes, 1)
    while dia.weekday() != 0:                       # 0 = segunda
        dia += timedelta(days=1)
    return dia


def montar_casos_de_datas(hoje: date) -> list[dict]:
    """Os casos de datas, com o prazo certo calculado em Python.

    As contas seguem as mesmas regras que estão no system prompt.
    """
    ano_que_vem, mes_que_vem = mes_seguinte(hoje)

    # "último dia útil do mês": o deste mês; se já passou, o do mês que vem
    aluguel = ultimo_dia_util(hoje.year, hoje.month)
    if aluguel < hoje:
        aluguel = ultimo_dia_util(ano_que_vem, mes_que_vem)

    # "semana que vem" começa na próxima segunda-feira
    proxima_segunda = hoje + timedelta(days=7 - hoje.weekday())
    quarta_da_semana_que_vem = proxima_segunda + timedelta(days=2)

    return [
        {"pedido": "pagar o aluguel no último dia útil do mês",
         "tipo": "TAREFA", "prazo": aluguel.isoformat()},
        {"pedido": "pagar o condomínio no dia 5 do mês que vem",
         "tipo": "TAREFA", "prazo": date(ano_que_vem, mes_que_vem, 5).isoformat()},
        {"pedido": "mandar o relatório na quarta da semana que vem",
         "tipo": "TAREFA", "prazo": quarta_da_semana_que_vem.isoformat()},
        {"pedido": "ligar pro contador daqui a três semanas",
         "tipo": "TAREFA", "prazo": (hoje + timedelta(weeks=3)).isoformat()},
        {"pedido": "agendar a revisão do carro na primeira segunda-feira do mês que vem",
         "tipo": "TAREFA", "prazo": primeira_segunda(ano_que_vem, mes_que_vem).isoformat()},
    ]


def main() -> None:
    modo = sys.argv[1] if len(sys.argv) > 1 else "pensando"
    if modo not in ("pensando", "sem_pensar"):
        print("Use: python testar_datas.py pensando   ou   python testar_datas.py sem_pensar")
        sys.exit(1)
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Defina a variável de ambiente ANTHROPIC_API_KEY antes de rodar.")
        sys.exit(1)

    hoje = date.today()
    print(f"Hoje é {hoje.isoformat()}. Prazos esperados:")
    casos = montar_casos_de_datas(hoje)
    for caso in casos:
        print(f"  {caso['prazo']}  {caso['pedido']}")
    print()

    rodar(casos, montar_sistema(hoje), "datas", pensar=(modo == "pensando"))


if __name__ == "__main__":
    main()
