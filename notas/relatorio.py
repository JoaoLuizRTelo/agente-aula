"""Formatacao da turma em tabela de texto."""

from notas.calculo import media_ponderada, situacao
from notas.modelo import Aluno

COLUNAS = ("MATRICULA", "NOME", "AV1", "AV2", "AV3", "MEDIA", "SITUACAO")
LARGURAS = (12, 24, 6, 6, 6, 7, 11)


def _formatar_linha(valores: tuple[str, ...]) -> str:
    """Alinha os valores nas larguras fixas das colunas."""
    return "".join(str(v).ljust(largura) for v, largura in zip(valores, LARGURAS)).rstrip()


def linha_do_aluno(aluno: Aluno) -> str:
    """Monta a linha da tabela de um aluno.

    Sem as tres avaliacoes lancadas, media e situacao aparecem como ``-``.
    """
    notas = [f"{n:g}" for n in aluno.avaliacoes] + ["-"] * (3 - len(aluno.avaliacoes))
    if aluno.tem_todas_avaliacoes():
        media = media_ponderada(aluno.avaliacoes)
        texto_media, texto_situacao = f"{media:.2f}", situacao(media)
    else:
        texto_media, texto_situacao = "-", "pendente"
    return _formatar_linha(
        (aluno.matricula, aluno.nome, *notas, texto_media, texto_situacao)
    )


def tabela(alunos: list[Aluno]) -> str:
    """Monta a tabela completa da turma, com cabecalho e separador."""
    if not alunos:
        return "Nenhum aluno cadastrado."

    cabecalho = _formatar_linha(COLUNAS)
    separador = "-" * len(cabecalho)
    return "\n".join([cabecalho, separador, *(linha_do_aluno(a) for a in alunos)])
