"""Testes da persistencia em CSV."""

from notas.armazenamento import buscar, carregar, salvar
from notas.modelo import Aluno


def test_carregar_arquivo_inexistente_devolve_lista_vazia(tmp_path):
    assert carregar(tmp_path / "nao-existe.csv") == []


def test_salvar_e_carregar_preserva_os_dados(tmp_path):
    csv = tmp_path / "turma.csv"
    originais = [
        Aluno(matricula="2026001", nome="Ana", avaliacoes=[7, 8, 9]),
        Aluno(matricula="2026002", nome="Bruno", avaliacoes=[5, 6, 4]),
    ]

    salvar(originais, csv)
    recarregados = carregar(csv)

    assert recarregados == originais


def test_aluno_sem_notas_sobrevive_ao_ciclo(tmp_path):
    csv = tmp_path / "turma.csv"
    salvar([Aluno(matricula="2026003", nome="Carla")], csv)

    (aluno,) = carregar(csv)
    assert aluno.nome == "Carla"
    assert aluno.avaliacoes == []


def test_salvar_sobrescreve_o_conteudo_anterior(tmp_path):
    csv = tmp_path / "turma.csv"
    salvar([Aluno(matricula="2026001", nome="Ana")], csv)
    salvar([Aluno(matricula="2026002", nome="Bruno")], csv)

    (aluno,) = carregar(csv)
    assert aluno.matricula == "2026002"


def test_buscar_encontra_por_matricula_e_devolve_none_se_nao_existir():
    alunos = [Aluno(matricula="2026001", nome="Ana")]

    assert buscar(alunos, "2026001").nome == "Ana"
    assert buscar(alunos, "9999999") is None
