import pytest

import cnj

# Todos os números abaixo são sintéticos, com DV gerado pelo próprio algoritmo.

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
    ("valido", "congruente"),
    [
        # Pares em que o DV errado deixa o mesmo resto 1 no MOD 97 (DV e DV±97).
        # Conferir só "resto == 1" aceitaria o segundo; o DV do anexo é exato.
        ("0000017-02.2026.8.09.0001", "0000017-99.2026.8.09.0001"),
        ("0000043-97.2026.8.09.0001", "0000043-00.2026.8.09.0001"),
        ("0000030-98.2026.8.09.0001", "0000030-01.2026.8.09.0001"),
    ],
)
def test_dv_congruente_mod_97_nao_vale(valido, congruente):
    assert cnj.validar(valido) is True
    assert cnj.validar(congruente) is False


@pytest.mark.parametrize(
    "numero",
    [
        "",
        "00000014820268090001\n",  # quebra de linha no fim
        " 0000001-48.2026.8.09.0001",  # espaço no início
        "0000001-48.2026.8.09.00011",  # dígito sobrando
        "00000011720260090001",  # segmento 0 sem máscara, DV correto
        "0000001-48-2026-8-09-0001",  # separadores errados
        "0000001-48.2026.8.09-0001",  # separador errado só no fim
        "٠٠٠٠٠٠١٤٨٢٠٢٦٨٠٩٠٠٠١",  # dígitos arábico-índicos (não ASCII)
        "٠٠٠٠٠٠١-٤٨.٢٠٢٦.٨.٠٩.٠٠٠١",  # idem, com máscara
    ],
)
def test_formas_invalidas_retornam_false(numero):
    assert cnj.validar(numero) is False


@pytest.mark.parametrize("entrada", [None, 20268090001, b"00000014820268090001", ["0000001-48.2026.8.09.0001"]])
def test_tipo_errado_retorna_false_sem_excecao(entrada):
    assert cnj.validar(entrada) is False
