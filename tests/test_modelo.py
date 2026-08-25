"""Testes da estrutura de dados do aluno."""

from notas.modelo import Aluno


def test_aluno_novo_comeca_sem_avaliacoes():
    aluno = Aluno(matricula="2026001", nome="Ana")
    assert aluno.avaliacoes == []


def test_tem_todas_avaliacoes_so_com_tres_notas():
    aluno = Aluno(matricula="2026001", nome="Ana")
    assert not aluno.tem_todas_avaliacoes()

    aluno.avaliacoes = [7, 8]
    assert not aluno.tem_todas_avaliacoes()

    aluno.avaliacoes = [7, 8, 9]
    assert aluno.tem_todas_avaliacoes()
