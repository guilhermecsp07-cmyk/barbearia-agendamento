"""
relatorios.py
Relatórios simples gerados a partir das listas em memória.
"""

import dados
import utils
import agendamentos
import servicos
import barbeiros


def agenda_do_dia():
    utils.titulo("AGENDA DO DIA")
    data = utils.ler_data("Data", permitir_passado=True)
    do_dia = [a for a in dados.agendamentos if a["data"] == data and a["status"] == "Agendado"]
    agendamentos.listar_agendamentos(do_dia, mostrar_titulo=False)
    print(f"\nTotal de atendimentos marcados: {len(do_dia)}")


def faturamento():
    """Soma o valor dos atendimentos concluídos, total e por barbeiro."""
    utils.titulo("FATURAMENTO")
    concluidos = [a for a in dados.agendamentos if a["status"] == "Concluído"]
    if not concluidos:
        print("Nenhum atendimento concluído ainda.")
        return

    total = 0
    por_barbeiro = {}
    for a in concluidos:
        serv = servicos.buscar_servico(a["servico_id"])
        bar = barbeiros.buscar_barbeiro(a["barbeiro_id"])
        valor = serv["preco"] if serv else 0
        nome = bar["nome"] if bar else "(removido)"
        total += valor
        por_barbeiro[nome] = por_barbeiro.get(nome, 0) + valor

    print("Por barbeiro:")
    for nome, valor in por_barbeiro.items():
        print(f"  {nome:<15} {utils.formatar_preco(valor)}")
    utils.linha("-")
    print(f"TOTAL: {utils.formatar_preco(total)}")


def servicos_mais_realizados():
    utils.titulo("SERVIÇOS MAIS REALIZADOS")
    contagem = {}
    for a in dados.agendamentos:
        if a["status"] == "Concluído":
            serv = servicos.buscar_servico(a["servico_id"])
            nome = serv["nome"] if serv else "(removido)"
            contagem[nome] = contagem.get(nome, 0) + 1
    if not contagem:
        print("Nenhum atendimento concluído ainda.")
        return
    ranking = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    for posicao, (nome, qtd) in enumerate(ranking, start=1):
        print(f"{posicao}º {nome:<18} {qtd} atendimento(s)")


def resumo_geral():
    utils.titulo("RESUMO GERAL")
    print(f"Clientes cadastrados : {len(dados.clientes)}")
    print(f"Barbeiros            : {len(dados.barbeiros)}")
    print(f"Serviços             : {len(dados.servicos)}")
    utils.linha("-")
    for status in ("Agendado", "Concluído", "Cancelado"):
        qtd = len([a for a in dados.agendamentos if a["status"] == status])
        print(f"Agendamentos {status:<10}: {qtd}")


def menu_relatorios():
    while True:
        utils.titulo("RELATÓRIOS")
        print("1 - Agenda do dia")
        print("2 - Faturamento")
        print("3 - Serviços mais realizados")
        print("4 - Resumo geral")
        print("0 - Voltar")
        utils.linha()
        opcao = utils.ler_opcao()

        if opcao == "1":
            agenda_do_dia()
        elif opcao == "2":
            faturamento()
        elif opcao == "3":
            servicos_mais_realizados()
        elif opcao == "4":
            resumo_geral()
        elif opcao == "0":
            return
        else:
            print("Opção inválida!")
        utils.pausar()
