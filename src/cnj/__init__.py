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

# [0-9] em vez de \d: \d aceita dígitos Unicode (ex.: "١").
_COM_MASCARA = re.compile(
    r"([0-9]{7})-([0-9]{2})\.([0-9]{4})\.([0-9])\.([0-9]{2})\.([0-9]{4})"
)
_SEM_MASCARA = re.compile(r"([0-9]{7})([0-9]{2})([0-9]{4})([0-9])([0-9]{2})([0-9]{4})")


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara."""
    raise NotImplementedError


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto.

    Aceita só a máscara completa ou os 20 dígitos. Qualquer outra entrada
    devolve ``False``, sem levantar exceção.
    """
    if not isinstance(numero, str):
        return False
    partes = _COM_MASCARA.fullmatch(numero) or _SEM_MASCARA.fullmatch(numero)
    if partes is None:
        return False
    sequencial, dv, ano, segmento, tribunal, origem = partes.groups()
    if segmento == "0":
        return False
    # Anexo VIII da Resolução CNJ 65/2008 (ISO 7064 MOD 97-10), itens III-IV:
    # DV = 98 - (NNNNNNNAAAAJTROOOO00 mod 97). Comparar com o DV recalculado,
    # e não só conferir resto 1, porque 00/97, 01/98 e 02/99 deixam o mesmo resto.
    calculado = 98 - int(sequencial + ano + segmento + tribunal + origem + "00") % 97
    return int(dv) == calculado
