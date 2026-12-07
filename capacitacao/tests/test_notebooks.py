"""Testa os notebooks de Engenharia de Dados.

Em todos, a primeira célula de código confere o ambiente: ela para a execução no Python global da
máquina, antes de qualquer instalação. Esse teste não precisa de pacotes.

Os do nível 0 (dados sintéticos, sem internet) também são executados.
Cada notebook roda duas vezes: como o aluno recebe, com as células "Sua vez" em branco, e com as
respostas guardadas nos metadados dessas células. Nas duas, nada pode quebrar; com as respostas,
toda conferência precisa passar. O único quadro [ERRO] permitido é o da célula marcada "falhar",
que faz um teste falhar de propósito.

Precisa de: duckdb, httpx, pandas, matplotlib, nbclient, nbformat e ipykernel. Sem eles, os testes
são pulados (`pip install duckdb httpx pandas matplotlib nbclient nbformat ipykernel`, num ambiente
virtual).
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(REPO, "notebooks")
TODOS = sorted(n for n in os.listdir(PASTA) if n.startswith("engenharia-") and n.endswith(".ipynb"))
NOTEBOOKS = sorted(n for n in os.listdir(PASTA) if n.startswith("engenharia-fundamentos-") and n.endswith(".ipynb"))
FALTAM = [m for m in ("duckdb", "httpx", "pandas", "matplotlib", "nbclient", "nbformat", "ipykernel")
          if importlib.util.find_spec(m) is None]


def executar(nome, com_respostas):
    import nbformat
    from nbclient import NotebookClient

    nb = nbformat.read(os.path.join(PASTA, nome), as_version=4)
    for c in nb.cells:
        if "ambiente" in c.metadata.get("tags", []):
            c.source = "pass  # a conferência do ambiente tem teste próprio"
        if c.cell_type == "code" and c.source.startswith("%pip"):
            c.source = "pass  # pacotes já instalados no ambiente de teste"
        resposta = c.metadata.get("govhub", {}).get("resposta")
        if com_respostas and resposta:
            c.source = resposta
    pasta = tempfile.mkdtemp()
    try:
        NotebookClient(nb, timeout=180, kernel_name="python3", resources={"metadata": {"path": pasta}}).execute()
    finally:
        shutil.rmtree(pasta, ignore_errors=True)
    return nb


def saida(celula):
    partes = []
    for o in celula.get("outputs", []):
        if o.get("output_type") == "stream":
            partes.append(o["text"])
        elif "data" in o:
            partes.append(o["data"].get("text/html", o["data"].get("text/plain", "")))
    return "".join(partes)


def primeira_celula_de_codigo(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8") as arquivo:
        celula = next(c for c in json.load(arquivo)["cells"] if c["cell_type"] == "code")
    return celula["metadata"].get("tags", []), "".join(celula["source"])


class AmbienteAntesDeInstalar(unittest.TestCase):
    def test_a_primeira_celula_de_codigo_confere_o_ambiente(self):
        fontes = set()
        for nome in TODOS:
            with self.subTest(nome=nome):
                tags, fonte = primeira_celula_de_codigo(nome)
                self.assertIn("ambiente", tags)
                fontes.add(fonte)
        self.assertEqual(len(fontes), 1, "a conferência deve ser igual em todos os notebooks")

    def test_so_barra_o_python_global_e_o_antigo(self):
        _, fonte = primeira_celula_de_codigo(TODOS[0])
        casos = [
            # nome, prefixo, dentro do Docker, variáveis, versão, passa
            ("global", "/usr", False, {}, (3, 12), False),
            ("conda base", "/opt/conda", False, {}, (3, 12), False),
            ("ambiente virtual", "/home/a/.venv", False, {}, (3, 12), True),
            ("ambiente do conda", "/opt/conda/envs/estudo", False, {}, (3, 12), True),
            ("Colab", "/usr", False, {"COLAB_RELEASE_TAG": "x"}, (3, 12), True),
            ("Docker", "/usr", True, {}, (3, 11), True),
            ("JupyterHub", "/usr", False, {"JUPYTERHUB_USER": "a"}, (3, 12), True),
            ("Python antigo", "/home/a/.venv", False, {}, (3, 9), False),
        ]
        for caso, prefixo, docker, variaveis, versao, passa in casos:
            with self.subTest(caso=caso), \
                    mock.patch.object(sys, "prefix", prefixo), \
                    mock.patch.object(sys, "base_prefix", "/usr" if prefixo != "/opt/conda" else prefixo), \
                    mock.patch.object(sys, "version_info", versao), \
                    mock.patch("os.path.exists", return_value=docker), \
                    mock.patch.dict(os.environ, variaveis, clear=True), \
                    contextlib.redirect_stdout(io.StringIO()):
                if passa:
                    exec(fonte, {})
                else:
                    with self.assertRaises(RuntimeError):
                        exec(fonte, {})


@unittest.skipIf(FALTAM, "faltam pacotes para executar os notebooks: " + ", ".join(FALTAM))
class NotebooksDoNivel0(unittest.TestCase):
    def test_ha_seis_notebooks(self):
        self.assertEqual(len(NOTEBOOKS), 6, NOTEBOOKS)

    def test_rodam_como_o_aluno_recebe(self):
        for nome in NOTEBOOKS:
            with self.subTest(nome=nome):
                nb = executar(nome, com_respostas=False)
                pendentes = sum("Ainda sem resposta" in saida(c) for c in nb.cells if c.cell_type == "code")
                self.assertGreaterEqual(pendentes, 1, "a conferência deve pedir a resposta que falta")

    def test_respostas_passam_nas_conferencias(self):
        for nome in NOTEBOOKS:
            with self.subTest(nome=nome):
                nb = executar(nome, com_respostas=True)
                for c in nb.cells:
                    if c.cell_type != "code":
                        continue
                    texto = saida(c)
                    self.assertNotIn("Ainda sem resposta", texto)
                    if "falhar" not in c.metadata.get("tags", []):
                        self.assertNotIn("[ERRO]", texto, c.source[:80])


if __name__ == "__main__":
    unittest.main()
