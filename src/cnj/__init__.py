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

# [0-9] e não \d: \d também casa dígitos não ASCII (ex.: arábico-índicos).
_COM_MASCARA = re.compile(
    r"([0-9]{7})-([0-9]{2})\.([0-9]{4})\.([0-9])\.([0-9]{2})\.([0-9]{4})"
)
_SEM_MASCARA = re.compile(
    r"([0-9]{7})([0-9]{2})([0-9]{4})([0-9])([0-9]{2})([0-9]{4})"
)


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara."""
    raise NotImplementedError


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto.

    Aceita só a máscara completa ou os 20 dígitos corridos; qualquer outra
    entrada (inclusive tipos que não sejam ``str``) devolve ``False``.
    """
    if not isinstance(numero, str):
        return False
    casamento = _COM_MASCARA.fullmatch(numero) or _SEM_MASCARA.fullmatch(numero)
    if casamento is None:
        return False
    n, dv, ano, segmento, tribunal, origem = casamento.groups()
    if segmento == "0":
        return False
    # Anexo VIII da Resolução 65, itens III e IV: DV = 98 - (base * 100 mod 97),
    # com base = NNNNNNN AAAA J TR OOOO. Compara-se o DV exato: conferir só
    # "resto 1" (item VI) aceitaria também 00, 01 e 99, congruentes a 97, 98 e 02.
    base = int(n + ano + segmento + tribunal + origem)
    return int(dv) == 98 - (base * 100) % 97
