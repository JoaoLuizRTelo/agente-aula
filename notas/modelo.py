"""Estrutura de dados de um aluno."""

from dataclasses import dataclass, field


@dataclass
class Aluno:
    """Um aluno da turma, com matricula, nome e ate tres avaliacoes.

    As avaliacoes ficam numa lista de ate tres numeros. Um aluno recem
    cadastrado tem a lista vazia; as notas sao lancadas depois.
    """

    matricula: str
    nome: str
    avaliacoes: list[float] = field(default_factory=list)

    def tem_todas_avaliacoes(self) -> bool:
        """Diz se as tres avaliacoes ja foram lancadas."""
        return len(self.avaliacoes) == 3
