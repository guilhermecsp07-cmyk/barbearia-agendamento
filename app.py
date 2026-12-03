"""
app.py
Arquivo principal: mostra o menu e chama cada módulo.
Execute com:  python app.py
"""

import dados
import utils
import clientes
import barbeiros
import servicos
import agendamentos
import relatorios


def tela_inicial():
    print()
    utils.linha()
    print("HR DU CORTE".center(40))
    print("Sistema de Agendamento".center(40))
    utils.linha()


def menu_principal():
    print("\nMENU PRINCIPAL")
    print("1 - Gerenciar Clientes")
    print("2 - Gerenciar Barbeiros")
    print("3 - Gerenciar Serviços")
    print("4 - Agendamentos")
    print("5 - Relatórios")
    print("0 - Sair do Sistema")
    utils.linha()


def main():
    tela_inicial()
    if utils.confirmar("Deseja carregar dados de exemplo?"):
        dados.carregar_exemplos()
        print("Dados de exemplo carregados!")

    while True:
        tela_inicial()
        menu_principal()
        opcao = utils.ler_opcao()

        if opcao == "1":
            clientes.menu_clientes()
        elif opcao == "2":
            barbeiros.menu_barbeiros()
        elif opcao == "3":
            servicos.menu_servicos()
        elif opcao == "4":
            agendamentos.menu_agendamentos()
        elif opcao == "5":
            relatorios.menu_relatorios()
        elif opcao == "0":
            print("\nEncerrando... Os dados em memória serão perdidos. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nSistema encerrado.")
