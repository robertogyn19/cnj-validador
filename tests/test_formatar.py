import pytest

import cnj

# Número sintético: DV 48 calculado por ISO 7064 MOD 97-10 sobre
# sequencial 0000001, ano 2026, segmento 8, tribunal 09, origem 0001.
DIGITOS = "00000014820268090001"


def test_formata_vinte_digitos_com_a_mascara():
    assert cnj.formatar(DIGITOS) == "0000001-48.2026.8.09.0001"


@pytest.mark.parametrize(
    "entrada",
    [
        "",
        DIGITOS[:-1],  # 19 dígitos
        DIGITOS + "0",  # 21 dígitos
    ],
)
def test_rejeita_quantidade_de_digitos_diferente_de_vinte(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


@pytest.mark.parametrize(
    "entrada",
    [
        "0000001-48.2026.8.09.0001",  # já mascarado
        "0000001482026809000a",  # letra
        " 0000001482026809000",  # espaço
        "0000001482026809000\n",  # quebra de linha
        "000000148202680900０1",  # dígito de largura total (Unicode)
        "000000148202680900٠1",  # dígito arábico-índico (Unicode)
    ],
)
def test_rejeita_caractere_que_nao_e_digito(entrada):
    with pytest.raises(cnj.NumeroCNJInvalido):
        cnj.formatar(entrada)


def test_nao_valida_digito_verificador():
    # DV trocado de 48 para 00: formatar só aplica a máscara.
    assert cnj.formatar("00000010020268090001") == "0000001-00.2026.8.09.0001"
