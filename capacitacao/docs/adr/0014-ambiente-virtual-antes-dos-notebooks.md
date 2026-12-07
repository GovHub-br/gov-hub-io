# ADR 0014 — Ambiente virtual antes dos notebooks

## Contexto

Os notebooks instalam pacotes na primeira execução, com `%pip install`. Nenhum deles falava em ambiente virtual: no VS Code, os pacotes iam para o Python do computador, e em sistemas que protegem esse Python o `pip` costuma recusar a instalação.

## Decisão

- Todo notebook de Engenharia de Dados ganha a seção **Antes de rodar**, com os comandos para macOS, Linux e Windows. Um ambiente só (`estudo-govhub/.venv`) serve para todos.
- A primeira célula de código **para a execução** no Python global ou anterior ao 3.10. Só o texto não bastaria: quem usa "Executar tudo" não lê antes.
- Passam sem ambiente virtual os lugares que já são isolados: Google Colab, Docker (o Jupyter da aplicação), JupyterHub e ambientes nomeados do conda.

## Consequências

Um notebook novo precisa das duas células, e `tests/test_notebooks.py` cobra isso. Quem usar um lugar isolado que a célula não reconhece será barrado e terá de criar o ambiente virtual.
