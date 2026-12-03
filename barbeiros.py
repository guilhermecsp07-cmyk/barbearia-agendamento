"""
barbeiros.py
CRUD de Barbeiros: cadastrar, listar, alterar e excluir.
"""

import dados
import utils


def buscar_barbeiro(id_barbeiro):
    for b in dados.barbeiros:
        if b["id"] == id_barbeiro:
            return b
    return None


def listar_barbeiros():
    utils.titulo("BARBEIROS")
    if not dados.barbeiros:
        print("Nenhum barbeiro cadastrado.")
        return False
    for b in dados.barbeiros:
        print(f"{b['id']:>3} | {b['nome']:<20} | {b['especialidade']}")
    return True


def cadastrar_barbeiro():
    utils.titulo("NOVO BARBEIRO")
    nome = utils.ler_texto("Nome")
    especialidade = utils.ler_texto("Especialidade (ex.: Degradê, Barba)")

    # Regra: nome de barbeiro não se repete
    for b in dados.barbeiros:
        if b["nome"].lower() == nome.lower():
            print("\nJá existe um barbeiro com esse nome.")
            return

    dados.barbeiros.append({"id": dados.novo_id("barbeiro"), "nome": nome,
                            "especialidade": especialidade})
    print("\nBarbeiro cadastrado com sucesso!")


def alterar_barbeiro():
    if not listar_barbeiros():
        return
    id_barbeiro = utils.ler_numero("\nID do barbeiro a alterar", 1, 99999, inteiro=True)
    barbeiro = buscar_barbeiro(id_barbeiro)
    if barbeiro is None:
        print("Barbeiro não encontrado.")
        return

    print("(Pressione ENTER para manter o valor atual)")
    barbeiro["nome"] = utils.ler_texto("Nome", barbeiro["nome"])
    barbeiro["especialidade"] = utils.ler_texto("Especialidade", barbeiro["especialidade"])
    print("\nBarbeiro atualizado com sucesso!")


def excluir_barbeiro():
    if not listar_barbeiros():
        return
    id_barbeiro = utils.ler_numero("\nID do barbeiro a excluir", 1, 99999, inteiro=True)
    barbeiro = buscar_barbeiro(id_barbeiro)
    if barbeiro is None:
        print("Barbeiro não encontrado.")
        return

    # Regra: não excluir barbeiro com horários marcados
    for a in dados.agendamentos:
        if a["barbeiro_id"] == id_barbeiro and a["status"] == "Agendado":
            print("Esse barbeiro possui agendamentos ativos. Cancele-os antes de excluir.")
            return

    if utils.confirmar(f"Excluir '{barbeiro['nome']}'?"):
        dados.barbeiros.remove(barbeiro)
        print("Barbeiro excluído.")
    else:
        print("Operação cancelada.")


def menu_barbeiros():
    while True:
        utils.titulo("GERENCIAR BARBEIROS")
        print("1 - Cadastrar barbeiro")
        print("2 - Listar barbeiros")
        print("3 - Alterar barbeiro")
        print("4 - Excluir barbeiro")
        print("0 - Voltar")
        utils.linha()
        opcao = utils.ler_opcao()

        if opcao == "1":
            cadastrar_barbeiro()
        elif opcao == "2":
            listar_barbeiros()
        elif opcao == "3":
            alterar_barbeiro()
        elif opcao == "4":
            excluir_barbeiro()
        elif opcao == "0":
            return
        else:
            print("Opção inválida!")
        utils.pausar()
