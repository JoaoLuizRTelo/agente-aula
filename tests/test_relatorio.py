"""Testes da tabela da turma."""

from notas.modelo import Aluno
from notas.relatorio import linha_do_aluno, tabela


def test_tabela_vazia_avisa_que_nao_ha_alunos():
    assert tabela([]) == "Nenhum aluno cadastrado."


def test_linha_mostra_media_e_situacao_quando_ha_tres_notas():
    linha = linha_do_aluno(Aluno(matricula="2026001", nome="Ana", avaliacoes=[10, 10, 5]))

    assert "2026001" in linha
    assert "8.00" in linha
    assert "aprovado" in linha


def test_linha_fica_pendente_sem_as_tres_notas():
    linha = linha_do_aluno(Aluno(matricula="2026002", nome="Bruno", avaliacoes=[7]))

    assert "pendente" in linha
    assert "-" in linha


def test_tabela_tem_cabecalho_e_uma_linha_por_aluno():
    alunos = [
        Aluno(matricula="2026001", nome="Ana", avaliacoes=[7, 7, 7]),
        Aluno(matricula="2026002", nome="Bruno", avaliacoes=[4, 4, 4]),
    ]

    linhas = tabela(alunos).splitlines()

    assert "MATRICULA" in linhas[0]
    assert len(linhas) == 4  # cabecalho + separador + 2 alunos
