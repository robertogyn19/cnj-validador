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


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara."""
    raise NotImplementedError


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto.

    Aceita a máscara completa (``NNNNNNN-DD.AAAA.J.TR.OOOO``) ou só os 20
    dígitos. Qualquer outra forma, inclusive entrada que não seja ``str``,
    devolve ``False`` sem levantar exceção.
    """
    if not isinstance(numero, str):
        return False
    m = _COM_MASCARA.fullmatch(numero) or _SEM_MASCARA.fullmatch(numero)
    if m is None:
        return False
    n, dv, ano, segmento, tribunal, origem = m.groups()
    if segmento == "0":
        return False
    # Anexo da Resolução CNJ nº 65/2008 (ISO 7064 MOD 97-10): com o DV
    # deslocado para o fim, o número inteiro deve deixar resto 1 na divisão
    # por 97.
    return int(n + ano + segmento + tribunal + origem + dv) % 97 == 1


# [0-9] e não \d: \d casa dígitos Unicode (ex.: árabe-índicos).
_COM_MASCARA = re.compile(
    r"([0-9]{7})-([0-9]{2})\.([0-9]{4})\.([0-9])\.([0-9]{2})\.([0-9]{4})"
)
_SEM_MASCARA = re.compile(
    r"([0-9]{7})([0-9]{2})([0-9]{4})([0-9])([0-9]{2})([0-9]{4})"
)
