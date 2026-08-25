# CLI de Notas

Sistema de linha de comando para cadastrar alunos, lancar avaliacoes e
acompanhar a situacao de uma turma. Projeto do laboratorio da **Aula 02 --
Ambiente de Trabalho e o Agente no Terminal** (TEP 2026-2).

Sem dependencias externas alem do `pytest`: so biblioteca padrao, CSV local,
sem banco de dados e sem rede.

## Regras da disciplina

Cada aluno tem tres avaliacoes, com pesos **3, 3 e 4**:

```
media = (av1 * 3 + av2 * 3 + av3 * 4) / 10
```

| Media | Situacao |
|---|---|
| >= 7 | aprovado |
| >= 5 e < 7 | exame |
| < 5 | reprovado |

Aluno que ainda nao tem as tres notas aparece como `pendente`.

## Instalacao

Caminho Wd (Windows nativo, PowerShell) -- ver secao 2.1 da apostila:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pytest
```

No Linux ou no WSL, troque a ativacao por `source .venv/bin/activate`.

## Uso

```powershell
python -m notas
```

O menu abre assim:

```
=== Sistema de Notas ===
1 - Cadastrar aluno
2 - Lancar avaliacoes
3 - Listar turma
4 - Remover aluno
0 - Sair
```

### Exemplo completo

Cadastrar a Ana, lancar as notas dela e ver a turma:

```
Escolha: 1
Matricula: 2026001
Nome: Ana Souza
Aluno Ana Souza cadastrado.

Escolha: 2
Matricula do aluno: 2026001
Avaliacao 1: 10
Avaliacao 2: 10
Avaliacao 3: 5
Avaliacoes lancadas para Ana Souza.

Escolha: 3

MATRICULA   NOME                    AV1   AV2   AV3   MEDIA  SITUACAO
---------------------------------------------------------------------
2026001     Ana Souza               10    10    5     8.00   aprovado

Escolha: 0
Ate mais.
```

A media saiu `8.00` e nao `8.33` porque a terceira avaliacao pesa 4:
`(10*3 + 10*3 + 5*4) / 10 = 8.0`.

Para remover um aluno, opcao `4` e a matricula. A turma e salva no
`turma.csv` a cada operacao, entao fechar o programa nao perde nada.

## Testes

```powershell
pytest -q
```

```
.....................                                                    [100%]
21 passed in 0.22s
```

## Estrutura

```
notas/
  modelo.py         estrutura de dados do aluno
  calculo.py        media ponderada e classificacao
  armazenamento.py  leitura e escrita do CSV
  relatorio.py      formatacao da tabela
  cli.py            menu interativo
  __main__.py       ponto de entrada
tests/              um arquivo de teste por modulo
AGENTS.md           contexto do projeto para o agente
opencode.json       modelo padrao do OpenCode neste projeto
```

## Dados e credenciais

O `turma.csv` e o `.env` estao no `.gitignore` e nao vao para o
repositorio -- dados de alunos e chave de API nunca sao versionados.
Para configurar o acesso ao modelo, copie o `.env.example` para `.env` e
preencha a sua chave.
