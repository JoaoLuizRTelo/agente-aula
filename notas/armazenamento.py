"""Persistencia da turma em CSV local.

Sem banco de dados e sem rede, como pede a especificacao. O arquivo tem
cabecalho e uma linha por aluno: matricula, nome e as tres avaliacoes.
"""

import csv
from pathlib import Path

from notas.modelo import Aluno

ARQUIVO_PADRAO = Path("turma.csv")
CABECALHO = ["matricula", "nome", "avaliacao1", "avaliacao2", "avaliacao3"]


def carregar(caminho: Path = ARQUIVO_PADRAO) -> list[Aluno]:
    """Le a turma do CSV. Devolve lista vazia se o arquivo nao existir."""
    if not Path(caminho).exists():
        return []

    alunos: list[Aluno] = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            avaliacoes = [
                float(linha[coluna])
                for coluna in CABECALHO[2:]
                if linha.get(coluna) not in (None, "")
            ]
            alunos.append(
                Aluno(
                    matricula=linha["matricula"],
                    nome=linha["nome"],
                    avaliacoes=avaliacoes,
                )
            )
    return alunos


def salvar(alunos: list[Aluno], caminho: Path = ARQUIVO_PADRAO) -> None:
    """Grava a turma inteira no CSV, sobrescrevendo o conteudo anterior."""
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(CABECALHO)
        for aluno in alunos:
            notas_preenchidas = list(aluno.avaliacoes) + [""] * (3 - len(aluno.avaliacoes))
            escritor.writerow([aluno.matricula, aluno.nome, *notas_preenchidas])


def buscar(alunos: list[Aluno], matricula: str) -> Aluno | None:
    """Encontra um aluno pela matricula. Devolve ``None`` se nao existir."""
    for aluno in alunos:
        if aluno.matricula == matricula:
            return aluno
    return None
