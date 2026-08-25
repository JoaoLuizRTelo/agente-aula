"""Ponto de entrada: ``python -m notas``."""

from notas.cli import executar

if __name__ == "__main__":
    try:
        executar()
    except (KeyboardInterrupt, EOFError):
        print("\nAte mais.")
