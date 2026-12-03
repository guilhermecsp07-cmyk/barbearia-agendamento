"""
dados.py
Armazenamento em memória do sistema.
Todas as informações ficam em listas Python (não usamos arquivos nem banco de dados).
Ao fechar o programa, os dados são perdidos - como pede o enunciado.
"""

from datetime import date, timedelta

# Listas que guardam os registros (cada registro é um dicionário)
clientes = []
barbeiros = []
servicos = []
agendamentos = []

# Contadores para gerar IDs automáticos
_contadores = {"cliente": 0, "barbeiro": 0, "servico": 0, "agendamento": 0}


def novo_id(tipo):
    """Gera o próximo ID disponível para o tipo informado."""
    _contadores[tipo] += 1
    return _contadores[tipo]


def carregar_exemplos():
    """Preenche as listas com dados de exemplo (útil para testar e gravar o vídeo)."""
    clientes.append({"id": novo_id("cliente"), "nome": "Carlos Silva", "telefone": "83999990001"})
    clientes.append({"id": novo_id("cliente"), "nome": "Marcos Oliveira", "telefone": "83999990002"})
    clientes.append({"id": novo_id("cliente"), "nome": "Rafael Souza", "telefone": "83999990003"})

    barbeiros.append({"id": novo_id("barbeiro"), "nome": "João", "especialidade": "Degradê"})
    barbeiros.append({"id": novo_id("barbeiro"), "nome": "Pedro", "especialidade": "Barba"})

    servicos.append({"id": novo_id("servico"), "nome": "Corte", "preco": 35.0, "duracao": 30})
    servicos.append({"id": novo_id("servico"), "nome": "Barba", "preco": 25.0, "duracao": 30})
    servicos.append({"id": novo_id("servico"), "nome": "Corte + Barba", "preco": 55.0, "duracao": 60})

    # Data de exemplo: o próximo dia que não seja domingo (a barbearia fecha aos domingos)
    dia = date.today() + timedelta(days=1)
    while dia.weekday() == 6:
        dia += timedelta(days=1)
    data = dia.strftime("%d/%m/%Y")

    agendamentos.append({"id": novo_id("agendamento"), "cliente_id": 1, "barbeiro_id": 1,
                         "servico_id": 1, "data": data, "hora": "09:00", "status": "Agendado"})
    agendamentos.append({"id": novo_id("agendamento"), "cliente_id": 2, "barbeiro_id": 2,
                         "servico_id": 3, "data": data, "hora": "10:00", "status": "Agendado"})
