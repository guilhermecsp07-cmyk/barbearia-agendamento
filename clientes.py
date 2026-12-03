"""
clientes.py
CRUD de Clientes: cadastrar, listar, alterar e excluir.
"""

import dados
import utils


def buscar_cliente(id_cliente):
    """Retorna o cliente com o ID informado (ou None)."""
    for c in dados.clientes:
        if c["id"] == id_cliente:
            return c
    return None


def listar_clientes():
    utils.titulo("CLIENTES CADASTRADOS")
    if not dados.clientes:
        print("Nenhum cliente cadastrado.")
        return False
    for c in dados.clientes:
        print(f"{c['id']:>3} | {c['nome']:<25} | {c['telefone']}")
    return True


def cadastrar_cliente():
    utils.titulo("NOVO CLIENTE")
    nome = utils.ler_texto("Nome")
    telefone = utils.ler_telefone("Telefone com DDD")

    # Regra: não pode haver dois clientes com o mesmo telefone
    for c in dados.clientes:
        if c["telefone"] == telefone:
            print("\nJá existe um cliente com esse telefone.")
            return

    dados.clientes.append({"id": dados.novo_id("cliente"), "nome": nome, "telefone": telefone})
    print("\nCliente cadastrado com sucesso!")


def alterar_cliente():
    if not listar_clientes():
        return
    id_cliente = utils.ler_numero("\nID do cliente a alterar", 1, 99999, inteiro=True)
    cliente = buscar_cliente(id_cliente)
    if cliente is None:
        print("Cliente não encontrado.")
        return

    print("(Pressione ENTER para manter o valor atual)")
    nome = utils.ler_texto("Nome", cliente["nome"])
    telefone = utils.ler_telefone("Telefone", cliente["telefone"])

    for c in dados.clientes:
        if c["telefone"] == telefone and c["id"] != cliente["id"]:
            print("\nOutro cliente já usa esse telefone. Alteração cancelada.")
            return

    cliente["nome"] = nome
    cliente["telefone"] = telefone
    print("\nCliente atualizado com sucesso!")


def excluir_cliente():
    if not listar_clientes():
        return
    id_cliente = utils.ler_numero("\nID do cliente a excluir", 1, 99999, inteiro=True)
    cliente = buscar_cliente(id_cliente)
    if cliente is None:
        print("Cliente não encontrado.")
        return

    # Regra: não excluir cliente que ainda tem horário marcado
    for a in dados.agendamentos:
        if a["cliente_id"] == id_cliente and a["status"] == "Agendado":
            print("Esse cliente possui agendamento ativo. Cancele-o antes de excluir.")
            return

    if utils.confirmar(f"Excluir '{cliente['nome']}'?"):
        dados.clientes.remove(cliente)
        print("Cliente excluído.")
    else:
        print("Operação cancelada.")


def menu_clientes():
    while True:
        utils.titulo("GERENCIAR CLIENTES")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Alterar cliente")
        print("4 - Excluir cliente")
        print("0 - Voltar")
        utils.linha()
        opcao = utils.ler_opcao()

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            alterar_cliente()
        elif opcao == "4":
            excluir_cliente()
        elif opcao == "0":
            return
        else:
            print("Opção inválida!")
        utils.pausar()
