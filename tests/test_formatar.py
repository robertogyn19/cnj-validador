import pytest

import cnj

# Número sintético: DV 48 calculado pelo ISO 7064 MOD 97-10 sobre 0000001 2026 8 09 0001.
DIGITOS = "00000014820268090001"
FORMATADO = "0000001-48.2026.8.09.0001"


def test_formata_vinte_digitos_com_a_mascara():
    assert cnj.formatar(DIGITOS) == FORMATADO


@pytest.mark.parametrize(
    "entrada",
    [
        "",
        DIGITOS[:-1],  # 19 dígitos
        DIGITOS + "0",  # 21 dígitos
    ],
)
def test_rejeita_quantidade_diferente_de_vinte_digitos(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


@pytest.mark.parametrize(
    "entrada",
    [
        "0000001A820268090001",  # letra
        " 0000001482026809000",  # espaço
        "0000001482026809000-",  # pontuação
        "0000001482026809000\n",  # quebra de linha no fim
        FORMATADO,  # já com máscara
        "0000001482026809000١",  # dígito árabe-índico (Unicode, não ASCII)
        "0000001482026809000²",  # sobrescrito: str.isdigit() aceita
    ],
)
def test_rejeita_caractere_que_nao_e_digito(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


def test_nao_valida_digito_verificador():
    # Mesmo número com DV trocado: formatar não confere o DV.
    assert cnj.formatar("00000019920268090001") == "0000001-99.2026.8.09.0001"
