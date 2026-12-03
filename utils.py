"""
utils.py
Funções reutilizáveis: visual do terminal e leitura com validação.
Usar essas funções evita repetir código e mantém o sistema organizado.
"""

from datetime import datetime, date


# ---------- Visual ----------

def linha(caractere="=", tamanho=40):
    print(caractere * tamanho)


def titulo(texto):
    """Mostra um cabeçalho padronizado."""
    print()
    linha()
    print(texto.center(40))
    linha()


def pausar():
    input("\nPressione ENTER para continuar...")


def formatar_preco(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


# ---------- Leitura com validação ----------
# O parâmetro "atual" é usado nas alterações: se o usuário apertar ENTER,
# o valor antigo é mantido.

def ler_texto(mensagem, atual=None):
    """Lê um texto obrigatório (não aceita vazio)."""
    while True:
        sufixo = f" [{atual}]" if atual is not None else ""
        texto = input(f"{mensagem}{sufixo}: ").strip()
        if texto == "" and atual is not None:
            return atual
        if texto == "":
            print("  Campo obrigatório. Tente novamente.")
            continue
        return texto


def ler_numero(mensagem, minimo, maximo, atual=None, inteiro=False):
    """Lê um número dentro de um intervalo."""
    while True:
        sufixo = f" [{atual}]" if atual is not None else ""
        texto = input(f"{mensagem}{sufixo}: ").strip().replace(",", ".")
        if texto == "" and atual is not None:
            return atual
        try:
            valor = int(texto) if inteiro else float(texto)
        except ValueError:
            print("  Valor inválido. Digite apenas números.")
            continue
        if valor < minimo or valor > maximo:
            print(f"  O valor deve estar entre {minimo} e {maximo}.")
            continue
        return valor


def ler_telefone(mensagem, atual=None):
    """Lê um telefone com DDD (10 ou 11 dígitos, somente números)."""
    while True:
        sufixo = f" [{atual}]" if atual is not None else ""
        texto = input(f"{mensagem}{sufixo}: ").strip()
        if texto == "" and atual is not None:
            return atual
        numeros = "".join(c for c in texto if c.isdigit())
        if len(numeros) not in (10, 11):
            print("  Telefone inválido. Use DDD + número (10 ou 11 dígitos).")
            continue
        return numeros


def ler_data(mensagem, atual=None, permitir_passado=False):
    """Lê uma data no formato DD/MM/AAAA. Por padrão não aceita datas passadas
    nem domingos (a barbearia não abre aos domingos)."""
    while True:
        sufixo = f" [{atual}]" if atual is not None else ""
        texto = input(f"{mensagem} (DD/MM/AAAA){sufixo}: ").strip()
        if texto == "" and atual is not None:
            return atual
        try:
            data = datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            print("  Data inválida. Exemplo: 15/12/2026.")
            continue
        if not permitir_passado:
            if data < date.today():
                print("  Não é possível usar uma data que já passou.")
                continue
            if data.weekday() == 6:
                print("  A barbearia não abre aos domingos.")
                continue
        return data.strftime("%d/%m/%Y")


def ler_hora(mensagem, atual=None):
    """Lê um horário HH:MM. Atendimento das 09:00 às 19:00, em intervalos de 30 min."""
    while True:
        sufixo = f" [{atual}]" if atual is not None else ""
        texto = input(f"{mensagem} (HH:MM){sufixo}: ").strip()
        if texto == "" and atual is not None:
            return atual
        try:
            hora = datetime.strptime(texto, "%H:%M")
        except ValueError:
            print("  Hora inválida. Exemplo: 14:30.")
            continue
        minutos = hora.hour * 60 + hora.minute
        if minutos < 9 * 60 or minutos > 18 * 60 + 30:
            print("  Horário de atendimento: 09:00 às 19:00.")
            continue
        if hora.minute not in (0, 30):
            print("  Os horários são de 30 em 30 minutos (ex.: 09:00, 09:30).")
            continue
        return hora.strftime("%H:%M")


def confirmar(mensagem):
    """Pergunta sim/não. Retorna True para 's'."""
    while True:
        resp = input(f"{mensagem} (s/n): ").strip().lower()
        if resp in ("s", "n"):
            return resp == "s"
        print("  Digite 's' para sim ou 'n' para não.")


def ler_opcao(mensagem="Digite a opção desejada: "):
    """Lê a opção de um menu (sempre como texto, para não quebrar com letras)."""
    return input(mensagem).strip()
