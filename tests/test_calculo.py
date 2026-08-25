"""Testes da media ponderada e da classificacao."""

import pytest

from notas.calculo import APROVADO, EXAME, REPROVADO, media_ponderada, situacao


def test_media_ponderada_usa_pesos_3_3_4():
    # (10*3 + 10*3 + 5*4) / 10 = 8.0 -- a terceira nota pesa mais
    assert media_ponderada([10, 10, 5]) == 8.0


def test_media_ponderada_com_notas_iguais_devolve_a_propria_nota():
    assert media_ponderada([7, 7, 7]) == 7.0


def test_media_ponderada_arredonda_em_duas_casas():
    assert media_ponderada([8.35, 7.1, 9.2]) == 8.31


def test_media_ponderada_exige_tres_notas():
    with pytest.raises(ValueError):
        media_ponderada([7, 8])


@pytest.mark.parametrize(
    "media, esperado",
    [
        (10.0, APROVADO),
        (7.0, APROVADO),
        (6.99, EXAME),
        (5.0, EXAME),
        (4.99, REPROVADO),
        (0.0, REPROVADO),
    ],
)
def test_situacao_respeita_as_faixas(media, esperado):
    assert situacao(media) == esperado
