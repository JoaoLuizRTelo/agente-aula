"""Menu interativo do CLI de notas."""

from pathlib import Path

from notas import armazenamento, relatorio
from notas.modelo import Aluno

MENU = """
=== Sistema de Notas ===
1 - Cadastrar aluno
2 - Lancar avaliacoes
3 - Listar turma
4 - Remover aluno
0 - Sair
"""


def _ler_nota(rotulo: str) -> float:
    """Pede uma nota entre 0 e 10, insistindo ate receber valor valido."""
    while True:
        try:
            nota = float(input(f"{rotulo}: ").replace(",", "."))
        except ValueError:
            print("Valor invalido. Use numeros, por exemplo 7.5")
            continue
        if 0 <= nota <= 10:
            return nota
        print("A nota precisa estar entre 0 e 10.")


def cadastrar_aluno(alunos: list[Aluno]) -> None:
    """Cadastra um aluno novo, recusando matricula repetida."""
    matricula = input("Matricula: ").strip()
    if not matricula:
        print("Matricula nao pode ser vazia.")
        return
    if armazenamento.buscar(alunos, matricula):
        print(f"Ja existe aluno com a matricula {matricula}.")
        return

    nome = input("Nome: ").strip()
    if not nome:
        print("Nome nao pode ser vazio.")
        return

    alunos.append(Aluno(matricula=matricula, nome=nome))
    print(f"Aluno {nome} cadastrado.")


def lancar_avaliacoes(alunos: list[Aluno]) -> None:
    """Lanca as tres avaliacoes de um aluno, substituindo as anteriores."""
    matricula = input("Matricula do aluno: ").strip()
    aluno = armazenamento.buscar(alunos, matricula)
    if aluno is None:
        print(f"Nenhum aluno com a matricula {matricula}.")
        return

    aluno.avaliacoes = [_ler_nota(f"Avaliacao {i}") for i in (1, 2, 3)]
    print(f"Avaliacoes lancadas para {aluno.nome}.")


def listar_turma(alunos: list[Aluno]) -> None:
    """Mostra a turma em tabela."""
    print()
    print(relatorio.tabela(alunos))


def remover_aluno(alunos: list[Aluno]) -> None:
    """Remove um aluno da turma pela matricula."""
    matricula = input("Matricula do aluno: ").strip()
    aluno = armazenamento.buscar(alunos, matricula)
    if aluno is None:
        print(f"Nenhum aluno com a matricula {matricula}.")
        return

    alunos.remove(aluno)
    print(f"Aluno {aluno.nome} removido.")


def executar(caminho: Path = armazenamento.ARQUIVO_PADRAO) -> None:
    """Roda o menu ate o usuario escolher sair, salvando a cada operacao."""
    alunos = armazenamento.carregar(caminho)
    acoes = {
        "1": cadastrar_aluno,
        "2": lancar_avaliacoes,
        "3": listar_turma,
        "4": remover_aluno,
    }

    while True:
        print(MENU)
        opcao = input("Escolha: ").strip()

        if opcao == "0":
            print("Ate mais.")
            return
        acao = acoes.get(opcao)
        if acao is None:
            print("Opcao invalida.")
            continue

        acao(alunos)
        armazenamento.salvar(alunos, caminho)
