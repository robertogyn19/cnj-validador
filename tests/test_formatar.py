import pytest

from cnj import NumeroCNJInvalido, formatar


def test_formata_20_digitos_com_a_mascara():
    assert formatar("00000014820268090001") == "0000001-48.2026.8.09.0001"


@pytest.mark.parametrize(
    "entrada",
    [
        "",
        "0000001482026809000",  # 19 dígitos
        "000000148202680900011",  # 21 dígitos
    ],
)
def test_rejeita_quantidade_de_digitos_diferente_de_20(entrada):
    with pytest.raises(NumeroCNJInvalido):
        formatar(entrada)


@pytest.mark.parametrize(
    "entrada",
    [
        "0000001-48.2026.8.09.0001",  # já mascarado
        "0000001482026809000a",  # letra
        " 0000001482026809000",  # espaço
        "0000001482026809000١",  # dígito não ASCII (árabe-índico)
    ],
)
def test_rejeita_caractere_que_nao_e_digito(entrada):
    with pytest.raises(NumeroCNJInvalido):
        formatar(entrada)


def test_nao_valida_digito_verificador():
    # DV "00" é incorreto para este número, mas formatar só aplica a máscara.
    assert formatar("00000010020268090001") == "0000001-00.2026.8.09.0001"
