"""
servicos.py
CRUD de Serviços (corte, barba, etc.): cadastrar, listar, alterar e excluir.
"""

import dados
import utils


def buscar_servico(id_servico):
    for s in dados.servicos:
        if s["id"] == id_servico:
            return s
    return None


def listar_servicos():
    utils.titulo("SERVIÇOS")
    if not dados.servicos:
        print("Nenhum serviço cadastrado.")
        return False
    for s in dados.servicos:
        print(f"{s['id']:>3} | {s['nome']:<18} | {utils.formatar_preco(s['preco']):>10} "
              f"| {s['duracao']} min")
    return True


def cadastrar_servico():
    utils.titulo("NOVO SERVIÇO")
    nome = utils.ler_texto("Nome do serviço")

    # Regra: nome de serviço não se repete
    for s in dados.servicos:
        if s["nome"].lower() == nome.lower():
            print("\nJá existe um serviço com esse nome.")
            return

    preco = utils.ler_numero("Preço (R$)", 1, 1000)
    duracao = utils.ler_numero("Duração em minutos (15 a 180)", 15, 180, inteiro=True)

    dados.servicos.append({"id": dados.novo_id("servico"), "nome": nome,
                           "preco": preco, "duracao": duracao})
    print("\nServiço cadastrado com sucesso!")


def alterar_servico():
    if not listar_servicos():
        return
    id_servico = utils.ler_numero("\nID do serviço a alterar", 1, 99999, inteiro=True)
    servico = buscar_servico(id_servico)
    if servico is None:
        print("Serviço não encontrado.")
        return

    print("(Pressione ENTER para manter o valor atual)")
    servico["nome"] = utils.ler_texto("Nome", servico["nome"])
    servico["preco"] = utils.ler_numero("Preço (R$)", 1, 1000, servico["preco"])
    servico["duracao"] = utils.ler_numero("Duração (min)", 15, 180, servico["duracao"], inteiro=True)
    print("\nServiço atualizado com sucesso!")


def excluir_servico():
    if not listar_servicos():
        return
    id_servico = utils.ler_numero("\nID do serviço a excluir", 1, 99999, inteiro=True)
    servico = buscar_servico(id_servico)
    if servico is None:
        print("Serviço não encontrado.")
        return

    # Regra: não excluir serviço que está em agendamento ativo
    for a in dados.agendamentos:
        if a["servico_id"] == id_servico and a["status"] == "Agendado":
            print("Esse serviço está em agendamentos ativos. Cancele-os antes de excluir.")
            return

    if utils.confirmar(f"Excluir '{servico['nome']}'?"):
        dados.servicos.remove(servico)
        print("Serviço excluído.")
    else:
        print("Operação cancelada.")


def menu_servicos():
    while True:
        utils.titulo("GERENCIAR SERVIÇOS")
        print("1 - Cadastrar serviço")
        print("2 - Listar serviços")
        print("3 - Alterar serviço")
        print("4 - Excluir serviço")
        print("0 - Voltar")
        utils.linha()
        opcao = utils.ler_opcao()

        if opcao == "1":
            cadastrar_servico()
        elif opcao == "2":
            listar_servicos()
        elif opcao == "3":
            alterar_servico()
        elif opcao == "4":
            excluir_servico()
        elif opcao == "0":
            return
        else:
            print("Opção inválida!")
        utils.pausar()
