"""Número único de processo do CNJ (Resolução CNJ nº 65/2008).

Formato: NNNNNNN-DD.AAAA.J.TR.OOOO

- NNNNNNN: número sequencial do processo no ano, na unidade de origem
- DD: dígito verificador (ISO 7064 MOD 97-10)
- AAAA: ano de ajuizamento
- J: segmento do Judiciário (1 a 9)
- TR: tribunal
- OOOO: unidade de origem
"""


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara.

    Não confere o dígito verificador: para isso, use ``validar``.

    >>> formatar("00000014820268090001")
    '0000001-48.2026.8.09.0001'
    """
    # isascii() evita aceitar dígitos Unicode (ex.: "١"), que isdigit() aceita.
    if len(digitos) != 20 or not (digitos.isascii() and digitos.isdigit()):
        raise NumeroCNJInvalido(
            f"esperados exatamente 20 dígitos, recebido: {digitos!r}"
        )
    d = digitos
    return f"{d[:7]}-{d[7:9]}.{d[9:13]}.{d[13]}.{d[14:16]}.{d[16:]}"


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto."""
    raise NotImplementedError
