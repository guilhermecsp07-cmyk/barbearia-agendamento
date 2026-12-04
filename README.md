# ✂️ HR DU CORTE - Sistema de Agendamento

Projeto avaliativo da disciplina **Coding** (2ª Avaliação) - Centro Universitário Maurício de Nassau João Pessoa, curso de Análise e Desenvolvimento de Sistemas.

**Integrante:**
- Guilherme Camilo

---

## 1. Sobre o projeto

Sistema em **Python**, executado **somente pelo terminal**, para organizar o dia a dia de uma barbearia: cadastro de clientes, barbeiros e serviços, e o agendamento dos horários.

**Problema que resolve:** barbearias que marcam horário no papel ou no WhatsApp sofrem com horários duplicados e falta de controle. O sistema impede dois atendimentos ao mesmo tempo para o mesmo barbeiro e mostra a agenda e o faturamento de forma simples.

**Objetivos**
- Aplicar CRUD, funções e módulos em Python.
- Praticar validação de dados e regras de negócio.
- Trabalhar em equipe com GitHub (branches, commits e Pull Requests).

**Link do vídeo se encontra no final do readme**
---

## 2. Funcionalidades

| Menu | O que faz |
|---|---|
| **1 - Clientes** | Cadastrar, listar, alterar e excluir clientes |
| **2 - Barbeiros** | Cadastrar, listar, alterar e excluir barbeiros |
| **3 - Serviços** | Cadastrar, listar, alterar e excluir serviços (nome, preço, duração) |
| **4 - Agendamentos** | Agendar, listar, consultar por data, reagendar, concluir, cancelar e excluir registro |
| **5 - Relatórios** | Agenda do dia, faturamento, serviços mais realizados e resumo geral |

São **4 entidades com CRUD completo** (o enunciado pede no mínimo 2).

### Regras de negócio
- Telefone do cliente precisa ter DDD (10 ou 11 dígitos) e **não pode repetir**.
- Nome de barbeiro e de serviço **não pode repetir**.
- Preço de 1 a 1000 reais; duração de 15 a 180 minutos.
- Atendimento de **segunda a sábado**, das **09:00 às 19:00**, em horários de 30 em 30 minutos.
- **Não agenda em data passada nem aos domingos.**
- O serviço precisa **terminar até as 19:00**.
- **O mesmo barbeiro não pode ter dois atendimentos no mesmo horário** (considera a duração do serviço).
- Só agenda se já houver cliente, barbeiro e serviço cadastrados.
- Não exclui cliente, barbeiro ou serviço que estejam em **agendamento ativo**.
- Agendamento ativo só sai da lista depois de ser **concluído** ou **cancelado**.

---

## 3. Como executar

Requisito: **Python 3.8 ou superior** (não precisa instalar nenhuma biblioteca).

```bash
git clone <link-do-repositorio>
cd <pasta-do-projeto>
python app.py
```

Ao iniciar, o sistema pergunta se você quer **carregar dados de exemplo** (clientes, barbeiros, serviços e agendamentos) para testar mais rápido.

> ⚠️ Os dados ficam **somente em memória** (listas Python). Ao fechar o programa, tudo é perdido. Isso é uma exigência do trabalho.

---

## 4. Organização do código

Cada arquivo tem uma responsabilidade:

```
app.py            -> menu principal e ponto de entrada
dados.py          -> listas em memória, geração de IDs e dados de exemplo
utils.py          -> visual do terminal e leitura com validação (input)
clientes.py       -> CRUD de clientes
barbeiros.py      -> CRUD de barbeiros
servicos.py       -> CRUD de serviços
agendamentos.py   -> CRUD de agendamentos + regras de horário
relatorios.py     -> relatórios
```

**Como as peças se conectam:** `app.py` chama o menu de cada módulo. Os módulos guardam e leem tudo de `dados.py` e usam `utils.py` para pedir informações ao usuário sem repetir código. O módulo `agendamentos.py` usa os outros três para buscar cliente, barbeiro e serviço.

Cada registro é um **dicionário** guardado em uma **lista**. Exemplo de cliente: `{"id": 1, "nome": "Carlos Silva", "telefone": "83999990001"}`.

---

## 5. Utilização de IA

Utilizamos IA (Claude) como apoio no desenvolvimento. Todos os integrantes revisaram, testaram e conseguem explicar o código.

**Prompt 1 - Planejamento**
> "Preciso fazer um sistema em Python para terminal, com listas em memória, módulos e CRUD de pelo menos 2 entidades. Tema: agendamento de barbearia. Sugira as entidades e a divisão em arquivos."

*Objetivo:* definir o escopo e a estrutura dos módulos.
*Resultado:* ficaram definidas 4 entidades (clientes, barbeiros, serviços, agendamentos) e a divisão em um arquivo por assunto.

**Prompt 2 - Regras de negócio**
> "Quais regras de validação fazem sentido para uma barbearia? Explique como impedir dois agendamentos do mesmo barbeiro no mesmo horário considerando a duração do serviço."

*Objetivo:* entender como evitar conflito de horários.
*Resultado:* aprendemos a transformar horários em minutos e checar se dois intervalos se sobrepõem (função `tem_conflito`).

**Prompt 3 - Validação de entradas**
> "Como criar funções reutilizáveis para ler texto, número, telefone, data e hora com input() sem o programa quebrar quando o usuário digita errado?"

*Objetivo:* evitar erros de digitação e repetição de código.
*Resultado:* criamos o módulo `utils.py` com laços `while True` e `try/except`.

**Prompt 4 - Revisão e testes**
> "Revise meu código e sugira casos de teste: horário no domingo, data passada, conflito de barbeiro e exclusão de cliente com agendamento."

*Objetivo:* encontrar falhas antes da entrega.
*Resultado:* testamos esses casos e todos foram bloqueados corretamente.

---

## 6. Desenvolvimento colaborativo (GitHub)

- Repositório compartilhado entre os integrantes.
- Branch `main` protegida para o código final.
- Cada integrante trabalhou em uma branch própria (`feature/...`).
- Alterações levadas para a `main` por **Pull Requests** revisados por outro integrante.
- Histórico de commits disponível na aba *Commits* do repositório.

---

## 7. Vídeo explicativo

Link do vídeo: https://drive.google.com/file/d/1FRCHsQSlef7uMqXTjd_VXV3woQ7m5ZXZ/view?usp=sharing
    
