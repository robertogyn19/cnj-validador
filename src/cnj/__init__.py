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

# [0-9] e não \d: \d aceita dígitos Unicode (ex.: arábico-índicos).
_COM_MASCARA = re.compile(
    r"(?P<n>[0-9]{7})-(?P<dv>[0-9]{2})\.(?P<a>[0-9]{4})\.(?P<j>[0-9])\.(?P<tr>[0-9]{2})\.(?P<o>[0-9]{4})"
)
_SEM_MASCARA = re.compile(
    r"(?P<n>[0-9]{7})(?P<dv>[0-9]{2})(?P<a>[0-9]{4})(?P<j>[0-9])(?P<tr>[0-9]{2})(?P<o>[0-9]{4})"
)


def _calcular_dv(n: str, a: str, j: str, tr: str, o: str) -> int:
    """DV pelo anexo da Resolução CNJ 65/2008 (ISO 7064 MOD 97-10)."""
    return 98 - int(n + a + j + tr + o + "00") % 97


class NumeroCNJInvalido(ValueError):
    """Entrada que não pode ser um número CNJ."""


def formatar(digitos: str) -> str:
    """Recebe os 20 dígitos e devolve o número com a máscara."""
    raise NotImplementedError


def validar(numero: str) -> bool:
    """Diz se o número (com ou sem máscara) tem dígito verificador correto.

    Aceita só a máscara completa ou os 20 dígitos; qualquer outra entrada,
    inclusive de tipo diferente de ``str``, devolve ``False`` sem exceção.
    """
    if not isinstance(numero, str):
        return False
    m = _COM_MASCARA.fullmatch(numero) or _SEM_MASCARA.fullmatch(numero)
    if m is None or m["j"] == "0":
        return False
    # Compara com o DV calculado em vez de checar só "resto == 1": o resto
    # aceitaria também DV ± 97 (ex.: 99 no lugar de 02).
    return int(m["dv"]) == _calcular_dv(m["n"], m["a"], m["j"], m["tr"], m["o"])
