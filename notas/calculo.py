"""Media ponderada e situacao do aluno.

Regras da disciplina:

- pesos das tres avaliacoes: 3, 3 e 4 (somam 10)
- media >= 7 aprovado, >= 5 exame, < 5 reprovado
"""

PESOS = (3, 3, 4)

APROVADO = "aprovado"
EXAME = "exame"
REPROVADO = "reprovado"


def media_ponderada(avaliacoes: list[float]) -> float:
    """Calcula a media ponderada das tres avaliacoes, arredondada em 2 casas.

    Levanta ``ValueError`` se a quantidade de notas nao for exatamente tres.
    """
    if len(avaliacoes) != len(PESOS):
        raise ValueError(
            f"Sao necessarias {len(PESOS)} avaliacoes, recebidas {len(avaliacoes)}."
        )
    total = sum(nota * peso for nota, peso in zip(avaliacoes, PESOS))
    return round(total / sum(PESOS), 2)


def situacao(media: float) -> str:
    """Classifica a media em aprovado, exame ou reprovado."""
    if media >= 7:
        return APROVADO
    if media >= 5:
        return EXAME
    return REPROVADO
