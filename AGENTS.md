# Projeto -- CLI de Notas

Sistema de linha de comando para lancar e acompanhar as notas de uma
disciplina. Feito na Aula 02 de TEP (2026-2) como laboratorio de trabalho
com agente no terminal.

## Stack

Python 3.12 - pytest - biblioteca padrao apenas, sem dependencias externas.
Persistencia em CSV local: sem banco de dados e sem rede.

## Estrutura

Um modulo por responsabilidade, dentro do pacote `notas/`:

| Modulo | Responsabilidade |
|---|---|
| `modelo.py` | a estrutura de dados `Aluno` |
| `calculo.py` | media ponderada e classificacao |
| `armazenamento.py` | leitura e escrita do CSV |
| `relatorio.py` | formatacao da turma em tabela |
| `cli.py` | o menu interativo |
| `__main__.py` | ponto de entrada de `python -m notas` |

Os testes ficam em `tests/`, um arquivo por modulo testado.

## Regras do dominio

- Sao exatamente **3 avaliacoes** por aluno, com pesos **3, 3 e 4**.
- Media: `(av1*3 + av2*3 + av3*4) / 10`, arredondada em 2 casas.
- Situacao: `>= 7` aprovado, `>= 5` exame, `< 5` reprovado.
- Aluno sem as tres notas aparece como `pendente`, nunca como reprovado.
- Matricula e unica e identifica o aluno em todas as operacoes.

## Convencoes

- Um modulo por responsabilidade -- nao juntar duas no mesmo arquivo.
- Nomes de variaveis, funcoes e mensagens ao usuario em portugues.
- Toda funcao publica tem docstring e pelo menos um teste.
- Funcoes auxiliares internas comecam com `_`.
- Sem acentos no codigo-fonte, para evitar problemas de encoding no
  terminal do Windows.

## Comandos

- Testar: `pytest -q`
- Rodar: `python -m notas`
- Ambiente: `python -m venv .venv` e depois `.venv\Scripts\Activate.ps1`
  (PowerShell) -- este projeto segue o Caminho Wd da apostila.

## Nunca

- Nao versionar dados de alunos reais. O `turma.csv` esta no `.gitignore`.
- Nao escrever chave de API em nenhum arquivo do projeto. A credencial
  vive no `.env`, que nunca vai para o git.
- Nao instalar dependencia sem me perguntar antes -- a especificacao pede
  biblioteca padrao apenas.
- Nao adicionar banco de dados nem chamada de rede.
