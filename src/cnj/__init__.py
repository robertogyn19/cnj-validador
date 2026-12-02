"""Número único de processo do CNJ (Resolução CNJ nº 65/2008).

Formato: NNNNNNN-DD.AAAA.J.TR.OOOO

- NNNNNNN: número sequencial do processo no ano, na unidade de origem
- DD: dígito verificador (ISO 7064 MOD 97-10)
- AAAA: ano de ajuizamento
- J: segmento do Judiciário (1 a 9)
- TR: tribunal
- OOOO: unidade de origem
"""

import re

_VINTE_DIGITOS = re.compile(r"[0-9]{20}")


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara.

    Só aceita exatamente 20 dígitos ASCII (0-9); qualquer outra entrada levanta
    NumeroCNJInvalido. Não confere o dígito verificador: isso é papel de validar().
    """
    if not isinstance(digitos, str) or not _VINTE_DIGITOS.fullmatch(digitos):
        raise NumeroCNJInvalido(f"esperados 20 dígitos (0-9), recebido {digitos!r}")
    d = digitos
    return f"{d[0:7]}-{d[7:9]}.{d[9:13]}.{d[13]}.{d[14:16]}.{d[16:20]}"


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto."""
    raise NotImplementedError
