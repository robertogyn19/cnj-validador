import pytest

import cnj

# Tabela da issue #2 (todos os números são sintéticos).
CASOS_DA_ISSUE = [
    ("0000001-48.2026.8.09.0001", True),
    ("1234567-03.2025.8.09.0051", True),
    ("0710802-11.2024.4.01.0000", True),
    ("5000123-78.2023.5.18.0001", True),
    ("00000014820268090001", True),
    ("0000001-49.2026.8.09.0001", False),  # DV trocado
    ("0000001482026809000", False),  # 19 dígitos
    ("000000A-48.2026.8.09.0001", False),  # letra
    ("0000001-17.2026.0.09.0001", False),  # segmento 0
    ("000000148.2026.8.09.0001", False),  # máscara parcial
]


@pytest.mark.parametrize(("numero", "esperado"), CASOS_DA_ISSUE)
def test_casos_da_issue(numero, esperado):
    assert cnj.validar(numero) is esperado


@pytest.mark.parametrize(
    "entrada",
    [
        "",
        "0000001-48.2026.8.09.0001\n",  # quebra de linha no fim
        " 0000001-48.2026.8.09.0001",  # espaço no início
        "000000148202680900010",  # 21 dígitos
        "٠٠٠٠٠٠١٤٨٢٠٢٦٨٠٩٠٠٠١",  # dígitos não ASCII
        None,
        14820268090001,
    ],
)
def test_entrada_invalida_retorna_false_sem_excecao(entrada):
    assert cnj.validar(entrada) is False
