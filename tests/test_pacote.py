import cnj


def test_api_publica_existe():
    assert callable(cnj.formatar) and callable(cnj.validar)
    assert issubclass(cnj.NumeroCNJInvalido, ValueError)
