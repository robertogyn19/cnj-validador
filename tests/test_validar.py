"""Testes de cnj.validar.

Todos os números são sintéticos, gerados pelo próprio algoritmo do anexo da
Resolução CNJ nº 65/2008 (ISO 7064 MOD 97-10). Nenhum é número de processo real.
"""

import pytest

import cnj


@pytest.mark.parametrize(
    "numero",
    [
        "0000001-48.2026.8.09.0001",
        "1234567-03.2025.8.09.0051",
        "0710802-11.2024.4.01.0000",
        "5000123-78.2023.5.18.0001",
        "00000014820268090001",  # só os 20 dígitos
    ],
)
def test_validos(numero):
    assert cnj.validar(numero) is True


@pytest.mark.parametrize(
    "numero",
    [
        pytest.param("0000001-49.2026.8.09.0001", id="dv-trocado"),
        pytest.param("0000001482026809000", id="19-digitos"),
        pytest.param("000000A-48.2026.8.09.0001", id="letra"),
        pytest.param("0000001-17.2026.0.09.0001", id="segmento-0"),
        pytest.param("000000148.2026.8.09.0001", id="mascara-parcial"),
    ],
)
def test_invalidos(numero):
    assert cnj.validar(numero) is False


@pytest.mark.parametrize(
    "entrada",
    [
        pytest.param("", id="vazia"),
        pytest.param("000000148202680900010", id="21-digitos"),
        pytest.param("00000011720260090001", id="segmento-0-sem-mascara"),
        pytest.param("0000001-48.2026.8.09.0001\n", id="quebra-de-linha-final"),
        pytest.param(" 0000001-48.2026.8.09.0001", id="espaco-inicial"),
        pytest.param("0000001-48.2026.8.09.0001 ", id="espaco-final"),
        pytest.param("0000001-48-2026-8-09-0001", id="separadores-trocados"),
        pytest.param("0000001-48.2026.8.09.000١", id="digito-nao-ascii"),
        pytest.param(None, id="none"),
        pytest.param(20268090001, id="int"),
        pytest.param(b"00000014820268090001", id="bytes"),
    ],
)
def test_entradas_malformadas_retornam_false_sem_excecao(entrada):
    assert cnj.validar(entrada) is False
