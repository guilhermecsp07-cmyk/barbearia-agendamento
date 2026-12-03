# Guia de entrega - HR DU CORTE

Prazo: **04/12/2026 às 23:59, sem prorrogação.**

---

## PARTE 1 - GitHub (vale 2,0 pontos)

O professor quer ver **repositório compartilhado, branches, commits e Pull Requests**. Faça isso em grupo, cada um no seu computador.

### Quem cria o repositório (aluno 1)
1. No GitHub, clique em **New repository**. Nome: `barbearia-agendamento`. Marque **Add a README** só se NÃO for subir o README desta pasta (se subir, deixe desmarcado).
2. Em **Settings > Collaborators**, adicione os outros 2 integrantes.
3. No terminal, dentro da pasta do projeto:

```bash
git init
git add .
git commit -m "Primeira versão: estrutura do projeto e menu principal"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/barbearia-agendamento.git
git push -u origin main
```

### Todos os integrantes (cada um com sua branch)
```bash
git clone https://github.com/SEU-USUARIO/barbearia-agendamento.git
cd barbearia-agendamento
git checkout -b feature/seu-nome-modulo
```

Sugestão de divisão para ter histórico real:

| Integrante | Branch | O que faz |
|---|---|---|
| Aluno 1 | `feature/agendamentos` | Melhora/documenta `agendamentos.py` |
| Aluno 2 | `feature/clientes-barbeiros` | Melhora/documenta `clientes.py` e `barbeiros.py` |
| Aluno 3 | `feature/relatorios` | Melhora/documenta `servicos.py` e `relatorios.py` |

Faça pequenas melhorias de verdade (ex.: um comentário novo, uma mensagem mais clara, um relatório extra) e commits pequenos:

```bash
git add .
git commit -m "Descreve o que você mudou"
git push -u origin feature/seu-nome-modulo
```

### Pull Request
1. No GitHub, aparece o botão **Compare & pull request**. Clique.
2. Escreva um título e uma descrição curta do que mudou.
3. Outro integrante abre o PR, olha as mudanças (**Files changed**), comenta e clica em **Merge pull request**.
4. Repitam para os 3 integrantes: o professor vai ver os PRs e os commits de cada um.

> Dica: façam isso **hoje à noite**. O histórico precisa existir antes da entrega.

---

## PARTE 2 - Vídeo (vale 3,0 pontos, o maior peso!)

**Regras:** entre **5 e 10 minutos**, com **todos os integrantes participando**.
**Como gravar:** Meet/Teams/Zoom compartilhando a tela, ou OBS. Poste no YouTube (não listado) ou Drive e cole o link no README.

### Roteiro sugerido (≈ 8 minutos)

| Tempo | Quem | O que falar/mostrar |
|---|---|---|
| 0:00 - 0:40 | Aluno 1 | Apresentação do grupo, tema (barbearia) e o problema que resolve |
| 0:40 - 1:30 | Aluno 1 | Mostrar a **estrutura de arquivos** no VS Code e explicar cada módulo em uma frase |
| 1:30 - 2:30 | Aluno 2 | Rodar `python app.py`, carregar dados de exemplo, mostrar o **menu principal** |
| 2:30 - 3:30 | Aluno 2 | **Clientes**: cadastrar, listar, alterar, excluir. Mostrar uma validação (telefone inválido) |
| 3:30 - 4:15 | Aluno 3 | **Barbeiros e Serviços**: mostrar rapidamente o CRUD |
| 4:15 - 6:00 | Aluno 3 | **Agendamentos**: criar um agendamento, tentar **horário em conflito**, tentar **domingo**, reagendar, concluir e cancelar |
| 6:00 - 7:00 | Aluno 1 | **Relatórios**: agenda do dia, faturamento, serviços mais realizados |
| 7:00 - 8:00 | Aluno 2 | Mostrar no código **como funciona por dentro**: lista de dicionários em `dados.py`, função `tem_conflito` em `agendamentos.py` |
| 8:00 - 8:40 | Aluno 3 | Mostrar o **GitHub**: branches, commits e Pull Requests |
| 8:40 - 9:00 | Todos | Encerramento e agradecimento |

### O que explicar sobre o código (ponto forte na nota)
- **Dados em memória:** `dados.py` tem 4 listas; cada item é um dicionário; ao fechar o programa tudo some.
- **Módulos:** cada arquivo cuida de um assunto, e o `app.py` só chama os menus.
- **Validação reutilizável:** `utils.py` evita repetir código de leitura.
- **Regra principal:** `tem_conflito` converte horários em minutos e vê se dois intervalos se sobrepõem.

---

## PARTE 3 - Checklist final (confira antes das 23:59)

- [ ] Repositório com todos os arquivos `.py` e o `README.md`
- [ ] Nomes dos integrantes preenchidos no README
- [ ] Mínimo 3 prompts de IA descritos no README (já tem 4)
- [ ] Branches e Pull Requests feitos pelos 3 integrantes
- [ ] Link do vídeo colado no README
- [ ] Vídeo entre 5 e 10 min, com todos aparecendo/falando
- [ ] Repositório **público** (ou professor adicionado como colaborador)
- [ ] Link do repositório enviado na plataforma
- [ ] Todos leram o código e sabem explicar

## Possíveis perguntas do professor
- *Por que usar dicionários dentro de listas?* Cada dicionário representa um registro com campos nomeados, e a lista guarda vários registros.
- *Como evita dois agendamentos no mesmo horário?* Com a função `tem_conflito`, que compara início e fim de cada atendimento do mesmo barbeiro.
- *Por que dividir em módulos?* Organização, reaproveitamento e trabalho em equipe sem mexer no mesmo arquivo.
- *O que é `if __name__ == "__main__"`?* Garante que o programa só roda quando o `app.py` é executado diretamente.
