"""Casos de `cnj.validar` (todos sintéticos, gerados pelo próprio algoritmo)."""

import pytest

import cnj


@pytest.mark.parametrize(
    "numero",
    [
        "0000001-48.2026.8.09.0001",
        "1234567-03.2025.8.09.0051",
        "0710802-11.2024.4.01.0000",
        "5000123-78.2023.5.18.0001",
        "00000014820268090001",
    ],
)
def test_validos(numero):
    assert cnj.validar(numero) is True


@pytest.mark.parametrize(
    "numero, motivo",
    [
        ("0000001-49.2026.8.09.0001", "DV trocado"),
        ("0000001482026809000", "19 dígitos"),
        ("000000A-48.2026.8.09.0001", "letra"),
        ("0000001-17.2026.0.09.0001", "segmento 0"),
        ("000000148.2026.8.09.0001", "máscara parcial"),
        ("00000014920268090001", "DV trocado sem máscara"),
        ("0000001-47.2026.8.09.0001", "DV trocado com resto 0"),
    ],
)
def test_invalidos(numero, motivo):
    assert cnj.validar(numero) is False, motivo


@pytest.mark.parametrize(
    "entrada",
    [
        None,
        20,
        "",
        "0000001-48.2026.8.09.0001\n",  # quebra de linha no fim
        " 00000014820268090001",  # espaço no início
        "٠٠٠٠٠٠١-٤٨.٢٠٢٦.٨.٠٩.٠٠٠١",  # dígitos arábico-índicos do caso válido
    ],
)
def test_entrada_fora_do_formato_devolve_false_sem_excecao(entrada):
    assert cnj.validar(entrada) is False

