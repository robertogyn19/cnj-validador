import pytest

import cnj


def _digitos_sinteticos(sequencial: str, ano: str, segmento: str, tribunal: str, origem: str) -> str:
    """Monta os 20 dígitos calculando o DV (ISO 7064 MOD 97-10), sem número real."""
    base = int(sequencial + ano + segmento + tribunal + origem + "00")
    dv = 98 - base % 97
    return f"{sequencial}{dv:02d}{ano}{segmento}{tribunal}{origem}"


def test_formata_exemplo_da_issue():
    assert cnj.formatar("00000014820268090001") == "0000001-48.2026.8.09.0001"


def test_formata_numero_sintetico_gerado_pelo_algoritmo():
    digitos = _digitos_sinteticos("1234567", "2025", "4", "01", "9999")
    assert cnj.formatar(digitos) == f"1234567-{digitos[7:9]}.2025.4.01.9999"


def test_nao_valida_digito_verificador():
    # DV errado de propósito: formatar só aplica a máscara.
    assert cnj.formatar("00000019920268090001") == "0000001-99.2026.8.09.0001"


@pytest.mark.parametrize("entrada", ["", "0" * 19, "0" * 21, "0000001482026809000"])
def test_rejeita_tamanho_diferente_de_20(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


@pytest.mark.parametrize(
    "entrada",
    [
        "0000001-48.2026.8.09.0001",  # já formatado
        "0000001482026809000a",
        "000000148202680900 1",
        "0000001482026809000\n",
        "０" * 20,  # dígito Unicode de largura total
        "٠" * 20,  # dígito arábico-índico
        "²" * 20,  # sobrescrito: str.isdigit() aceita
    ],
)
def test_rejeita_caractere_que_nao_e_digito_ascii(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


@pytest.mark.parametrize("entrada", [None, 14820268090001])
def test_rejeita_entrada_que_nao_e_str(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)
