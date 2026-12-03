"""
agendamentos.py
CRUD de Agendamentos (o coração do sistema).
Um agendamento liga um cliente, um barbeiro e um serviço em uma data e hora.

Status possíveis: "Agendado", "Concluído" e "Cancelado".
"""

from datetime import datetime

import dados
import utils
import clientes
import barbeiros
import servicos

ABERTURA = 9 * 60      # 09:00 em minutos
FECHAMENTO = 19 * 60   # 19:00 em minutos


# ---------- Funções auxiliares ----------

def hora_para_minutos(hora):
    """Converte 'HH:MM' em minutos desde 00:00 (facilita comparar horários)."""
    h, m = hora.split(":")
    return int(h) * 60 + int(m)


def buscar_agendamento(id_agendamento):
    for a in dados.agendamentos:
        if a["id"] == id_agendamento:
            return a
    return None


def tem_conflito(barbeiro_id, data, hora, duracao, ignorar_id=None):
    """Regra de negócio principal: o mesmo barbeiro não pode ter dois
    atendimentos ao mesmo tempo. Compara o intervalo [início, fim) de cada um."""
    inicio = hora_para_minutos(hora)
    fim = inicio + duracao
    for a in dados.agendamentos:
        if a["id"] == ignorar_id or a["status"] != "Agendado":
            continue
        if a["barbeiro_id"] != barbeiro_id or a["data"] != data:
            continue
        serv = servicos.buscar_servico(a["servico_id"])
        inicio_b = hora_para_minutos(a["hora"])
        fim_b = inicio_b + (serv["duracao"] if serv else 30)
        if inicio < fim_b and inicio_b < fim:
            return True
    return False


def cabe_no_expediente(hora, duracao):
    """O atendimento precisa terminar até as 19:00."""
    return hora_para_minutos(hora) + duracao <= FECHAMENTO


def descrever(a):
    """Monta uma linha de texto com os dados do agendamento."""
    cli = clientes.buscar_cliente(a["cliente_id"])
    bar = barbeiros.buscar_barbeiro(a["barbeiro_id"])
    ser = servicos.buscar_servico(a["servico_id"])
    nome_cli = cli["nome"] if cli else "(removido)"
    nome_bar = bar["nome"] if bar else "(removido)"
    nome_ser = ser["nome"] if ser else "(removido)"
    return (f"{a['id']:>3} | {a['data']} {a['hora']} | {nome_cli:<16} | "
            f"{nome_bar:<10} | {nome_ser:<14} | {a['status']}")


def ordenar(lista):
    """Ordena por data e hora."""
    return sorted(lista, key=lambda a: datetime.strptime(f"{a['data']} {a['hora']}",
                                                         "%d/%m/%Y %H:%M"))


def escolher(mensagem, buscar):
    """Pede um ID e confirma que ele existe."""
    while True:
        id_item = utils.ler_numero(mensagem, 1, 99999, inteiro=True)
        item = buscar(id_item)
        if item is not None:
            return item
        print("  ID não encontrado. Tente novamente.")


# ---------- CRUD ----------

def listar_agendamentos(lista=None, mostrar_titulo=True):
    lista = dados.agendamentos if lista is None else lista
    if mostrar_titulo:
        utils.titulo("AGENDAMENTOS")
    if not lista:
        print("Nenhum agendamento encontrado.")
        return False
    print("ID  | Data/Hora        | Cliente          | Barbeiro   | Serviço        | Status")
    utils.linha("-", 82)
    for a in ordenar(lista):
        print(descrever(a))
    return True


def consultar_por_data():
    utils.titulo("CONSULTAR POR DATA")
    data = utils.ler_data("Data", permitir_passado=True)
    do_dia = [a for a in dados.agendamentos if a["data"] == data]
    listar_agendamentos(do_dia, mostrar_titulo=False)


def criar_agendamento():
    utils.titulo("NOVO AGENDAMENTO")

    # Regra: só agenda se já existir cliente, barbeiro e serviço
    if not dados.clientes or not dados.barbeiros or not dados.servicos:
        print("Cadastre ao menos 1 cliente, 1 barbeiro e 1 serviço antes de agendar.")
        return

    clientes.listar_clientes()
    cliente = escolher("\nID do cliente", clientes.buscar_cliente)
    barbeiros.listar_barbeiros()
    barbeiro = escolher("\nID do barbeiro", barbeiros.buscar_barbeiro)
    servicos.listar_servicos()
    servico = escolher("\nID do serviço", servicos.buscar_servico)

    while True:
        data = utils.ler_data("\nData")
        hora = utils.ler_hora("Hora")

        if not cabe_no_expediente(hora, servico["duracao"]):
            print("Esse serviço terminaria depois das 19:00. Escolha um horário mais cedo.")
        elif tem_conflito(barbeiro["id"], data, hora, servico["duracao"]):
            print(f"{barbeiro['nome']} já tem um atendimento nesse horário.")
        else:
            break
        if not utils.confirmar("Tentar outro horário?"):
            print("Agendamento cancelado.")
            return

    dados.agendamentos.append({
        "id": dados.novo_id("agendamento"),
        "cliente_id": cliente["id"],
        "barbeiro_id": barbeiro["id"],
        "servico_id": servico["id"],
        "data": data,
        "hora": hora,
        "status": "Agendado",
    })
    print(f"\nAgendado! {cliente['nome']} com {barbeiro['nome']} em {data} às {hora}.")


def reagendar():
    """Alterar: troca barbeiro, serviço, data ou hora de um agendamento ativo."""
    ativos = [a for a in dados.agendamentos if a["status"] == "Agendado"]
    if not listar_agendamentos(ativos):
        return
    ag = escolher("\nID do agendamento a alterar", buscar_agendamento)
    if ag["status"] != "Agendado":
        print("Só é possível alterar agendamentos com status 'Agendado'.")
        return

    print("(Pressione ENTER para manter o valor atual)")
    barbeiros.listar_barbeiros()
    barbeiro_id = utils.ler_numero("ID do barbeiro", 1, 99999, ag["barbeiro_id"], inteiro=True)
    barbeiro = barbeiros.buscar_barbeiro(barbeiro_id)
    if barbeiro is None:
        print("Barbeiro não encontrado. Alteração cancelada.")
        return

    servicos.listar_servicos()
    servico_id = utils.ler_numero("ID do serviço", 1, 99999, ag["servico_id"], inteiro=True)
    servico = servicos.buscar_servico(servico_id)
    if servico is None:
        print("Serviço não encontrado. Alteração cancelada.")
        return

    data = utils.ler_data("Data", ag["data"])
    hora = utils.ler_hora("Hora", ag["hora"])

    if not cabe_no_expediente(hora, servico["duracao"]):
        print("Esse serviço terminaria depois das 19:00. Alteração cancelada.")
        return
    if tem_conflito(barbeiro["id"], data, hora, servico["duracao"], ignorar_id=ag["id"]):
        print("Conflito de horário para esse barbeiro. Alteração cancelada.")
        return

    ag["barbeiro_id"] = barbeiro["id"]
    ag["servico_id"] = servico["id"]
    ag["data"] = data
    ag["hora"] = hora
    print("\nAgendamento atualizado com sucesso!")


def mudar_status(novo_status):
    """Marca um agendamento ativo como 'Concluído' ou 'Cancelado'."""
    ativos = [a for a in dados.agendamentos if a["status"] == "Agendado"]
    if not listar_agendamentos(ativos):
        return
    ag = escolher("\nID do agendamento", buscar_agendamento)
    if ag["status"] != "Agendado":
        print("Esse agendamento já foi finalizado ou cancelado.")
        return
    if utils.confirmar(f"Marcar como {novo_status}?"):
        ag["status"] = novo_status
        print(f"Agendamento marcado como {novo_status}.")
    else:
        print("Operação cancelada.")


def excluir_agendamento():
    """Remove o registro da lista (só permitido se não estiver ativo)."""
    if not listar_agendamentos():
        return
    ag = escolher("\nID do agendamento a excluir", buscar_agendamento)
    if ag["status"] == "Agendado":
        print("Agendamento ativo não pode ser excluído. Cancele ou conclua primeiro.")
        return
    if utils.confirmar("Excluir esse registro?"):
        dados.agendamentos.remove(ag)
        print("Registro excluído.")
    else:
        print("Operação cancelada.")


def menu_agendamentos():
    while True:
        utils.titulo("ORDENS DE AGENDAMENTO")
        print("1 - Novo agendamento")
        print("2 - Listar todos")
        print("3 - Consultar por data")
        print("4 - Alterar (reagendar)")
        print("5 - Concluir atendimento")
        print("6 - Cancelar agendamento")
        print("7 - Excluir registro")
        print("0 - Voltar")
        utils.linha()
        opcao = utils.ler_opcao()

        if opcao == "1":
            criar_agendamento()
        elif opcao == "2":
            listar_agendamentos()
        elif opcao == "3":
            consultar_por_data()
        elif opcao == "4":
            reagendar()
        elif opcao == "5":
            mudar_status("Concluído")
        elif opcao == "6":
            mudar_status("Cancelado")
        elif opcao == "7":
            excluir_agendamento()
        elif opcao == "0":
            return
        else:
            print("Opção inválida!")
        utils.pausar()
