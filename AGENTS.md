# AGENTS.md

## Domínio

Número único de processo do CNJ, Resolução CNJ nº 65/2008: `NNNNNNN-DD.AAAA.J.TR.OOOO`.

- `NNNNNNN` sequencial · `DD` dígito verificador · `AAAA` ano · `J` segmento (1 a 9) · `TR` tribunal · `OOOO` unidade de origem.
- O dígito verificador segue o anexo da resolução (ISO 7064 MOD 97-10).

## Como trabalhar

- Testes: `pip install -e .[dev]` e depois `pytest -q`.
- Escreva o teste antes do código e rode para ver falhar.
- Um PR por issue, com `Closes #N` no corpo e a saída do `pytest -q` colada.

## Limites

- Só números sintéticos nos testes, gerados pelo próprio algoritmo. Nunca número de processo real.
- Não altere o CI (`.github/workflows/`).
- Sem dependências além da biblioteca padrão.
