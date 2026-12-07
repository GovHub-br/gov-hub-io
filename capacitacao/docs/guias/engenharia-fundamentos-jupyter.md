# Preparar o Jupyter e olhar os dados

> Tipo: **Guia**

> Notebook: [engenharia-fundamentos-jupyter.ipynb](../../notebooks/engenharia-fundamentos-jupyter.ipynb) · Colab

Todas as práticas deste nível são notebooks. Este guia mostra três formas de abri-los e confere que tudo funciona. Ao mesmo tempo, você já olha as estações e as viagens da Pedala Aurora.

## O que você vai aprender

- O que é um notebook e por que ele roda célula por célula.
- Criar um ambiente virtual, para os pacotes não se misturarem com os do computador.
- Abrir um notebook no Colab, no VS Code ou no JupyterLab.
- Ler os três tipos de célula das práticas: observar, fazer e conferir.

## O que é um notebook

Um notebook (`.ipynb`) é um documento com dois tipos de célula: **texto**, com a explicação, e **código**, que você roda ali mesmo e cuja saída aparece logo abaixo. O que uma célula cria (uma variável, uma função, uma tabela) fica disponível para as células seguintes. Por isso a ordem importa: rode de cima para baixo.

![O notebook deste guia aberto no JupyterLab: à esquerda, a lista de arquivos; à direita, o cabeçalho azul-escuro com o título Preparar o Jupyter e olhar os dados, as seções O que você vai fazer e Como usar este notebook](../../assets/capturas/engenharia/fundamentos-jupyterlab-aberto.png)

## Escolha onde rodar

Os três caminhos levam ao mesmo resultado. Escolha um.

| Onde | Para quem | Como |
|---|---|---|
| **Google Colab** | Quem não quer instalar nada | Clique em **Abrir no Colab**, no cartão acima, e entre com uma conta Google |
| **VS Code** | Quem já usa o editor | Crie o ambiente virtual e escolha o `.venv` no notebook |
| **JupyterLab** | Quem prefere rodar no navegador, na própria máquina | Crie o ambiente virtual e rode `jupyter lab` |

No Colab não há nada a preparar: ele roda numa máquina temporária do Google. No VS Code e no JupyterLab, crie antes o ambiente virtual.

## Crie o ambiente virtual

Um **ambiente virtual** é uma pasta com um Python separado, só para estes estudos. Sem ele, cada pacote vai para o Python do computador, onde pode entrar em conflito com outros programas; em alguns sistemas, como o macOS com Homebrew e o Ubuntu recente, o `pip` costuma nem deixar instalar. Você cria **uma vez**, e ele serve para todos os notebooks da trilha.

No macOS e no Linux, num terminal:

<!-- explica: Mostra a versão do Python (precisa ser 3.10 ou mais nova), cria a pasta de estudo, cria dentro dela o ambiente virtual (a pasta .venv), ativa esse ambiente e instala nele o JupyterLab. Depois de ativado, o terminal passa a mostrar (.venv) no começo da linha. -->

```bash
python3 --version
mkdir -p ~/estudo-govhub
cd ~/estudo-govhub
python3 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab
```

No Windows, no PowerShell:

<!-- explica: Faz o mesmo no Windows: mostra a versão do Python (3.10 ou mais nova), cria a pasta de estudo e o ambiente virtual, ativa o ambiente e instala nele o JupyterLab. Se o comando py não existir, use python no lugar. -->

```powershell
py --version
mkdir $HOME\estudo-govhub
cd $HOME\estudo-govhub
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install jupyterlab
```

### Abra o notebook

Baixe o notebook e coloque-o na pasta `estudo-govhub`.

- **JupyterLab:** no mesmo terminal, com o ambiente ativado, rode `jupyter lab` e clique no arquivo.
- **VS Code:** instale as extensões **Python** e **Jupyter**, da Microsoft. Abra a pasta `estudo-govhub`, abra o notebook, clique em **Select Kernel** (ou **Selecionar Kernel**), no canto superior direito, e escolha **.venv**.

Nas próximas vezes, não crie o ambiente de novo, só ative:

<!-- explica: Entra na pasta de estudo, ativa o ambiente que já existe e abre o JupyterLab. No Windows, a segunda linha é .venv\Scripts\Activate.ps1. -->

```bash
cd ~/estudo-govhub
source .venv/bin/activate
jupyter lab
```

A primeira célula de código de cada notebook confere o ambiente: se ele estiver no Python do computador, a execução **para ali**, com uma mensagem, e nada é instalado. Com o ambiente certo, ela responde `[OK]`, e a célula seguinte instala os pacotes das práticas (`duckdb`, `httpx` e `pandas`).

## Como as práticas são organizadas

A primeira linha de cada célula de código diz o que fazer com ela:

| Começa com | O que fazer |
|---|---|
| `# Rode e observe` | Código pronto. Rode, leia a saída e compare com a explicação acima dela |
| `# Sua vez` | Complete o código onde está `None` e rode |
| `# Confira` | Rode depois da sua vez: ela mostra `[OK]` se está certo, `[ERRO]` com o que falta, ou `[AVISO]` se você ainda não respondeu |

Abaixo de cada "Sua vez" há um **Ver uma resposta**, recolhido. Tente antes de abrir.

![A parte final do notebook no JupyterLab: a célula Sua vez respondida com value_counts, a saída E05, a célula Confira com o quadro roxo [OK] Isso: E05 teve mais saídas em 01/06 e, abaixo, o botão recolhido Ver uma resposta](../../assets/capturas/engenharia/fundamentos-jupyterlab-sua-vez.png)

Cada notebook começa com **Antes de rodar**, que confere o ambiente, e **Preparação**. A Preparação instala os pacotes, carrega os quadros de conferência e cria o cenário. A célula do cenário fica recolhida: ela gera os dados e liga uma **API de mentira** dentro do próprio notebook, que se comporta como uma API de verdade. Você não precisa ler esse código para seguir.

## Passo a passo no notebook

**Passo 1, o ambiente responde.** Três quadros com `[OK]`: a versão do Python, a dos pacotes e a resposta `200` da API.

**Passo 2, as estações.** A tabela com as oito estações do cadastro.

**Passo 3, uma viagem.** A primeira página de 01/06. A resposta tem os campos de controle e a lista de viagens:

```text
{'data': '2026-06-01', 'pagina': 1, 'total_paginas': 3, 'total_registros': 88}
{'id_viagem': 'V5030',
 'id_usuario': 'U255',
 'estacao_saida': 'E08',
 'estacao_chegada': 'E08',
 'inicio': '2026-06-01T06:30:00-03:00',
 'fim': '2026-06-01T06:53:00-03:00'}
```

**Passo 4, um dia inteiro.** Um laço pede as três páginas, junta tudo numa tabela e desenha as viagens por hora:

```text
88 viagens em 3 páginas
```

**Sua vez.** Descubra a estação com mais saídas em 01/06. A resposta é `E05`, a Universidade.

## Se algo der errado

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `RuntimeError: Este é o Python global da sua máquina` | O notebook não está usando o ambiente virtual | Feche-o, ative o ambiente e abra com `jupyter lab`; no VS Code, troque o kernel para `.venv` |
| `RuntimeError: ... precisa do Python 3.10 ou mais novo` | O ambiente foi criado com um Python antigo | Instale um Python mais novo, apague a pasta `.venv` e crie o ambiente com ele, por exemplo `python3.12 -m venv .venv` |
| `ensurepip is not available`, ao criar o ambiente | Ubuntu e Debian não trazem essa parte do Python | Rode `sudo apt install python3-venv`, apague a pasta `.venv` e crie de novo |
| `running scripts is disabled`, ao ativar no Windows | O PowerShell bloqueia o arquivo de ativação | Rode `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e ative de novo |
| `ModuleNotFoundError: No module named 'duckdb'` | A célula `%pip install` não rodou, ou rodou em outro Python | Rode a primeira célula da Preparação; no VS Code, confira o Python escolhido |
| `NameError: name 'API' is not defined` | Uma célula rodou antes da Preparação | Rode o notebook de cima para baixo; no menu, **Run All** ou **Executar tudo** |
| `[AVISO]` **Ainda sem resposta**, na Confira | A célula Sua vez ainda tem `None` | Complete a célula Sua vez, rode-a e rode a Confira de novo |

## Confira o que entendeu

1. Você reiniciou o kernel e rodou direto a célula do Passo 4. O que acontece, e por quê?
2. Por que as práticas trazem uma API de mentira, em vez de usar uma API pública de verdade?

## Respostas comentadas

1. Um `NameError`: `httpx` e `API` foram criados pelas células anteriores, e reiniciar o kernel apaga tudo o que estava na memória, inclusive a API de mentira. Rode a Preparação e os passos anteriores antes.
2. Para que a prática funcione igual para todo mundo, sempre: sem internet instável, sem limite de pedidos e com os mesmos defeitos aparecendo nos mesmos lugares. Assim a aula pode mostrar a saída exata que você vai ver. As APIs de verdade aparecem nos níveis seguintes, com o PNCP.

## Próximos passos

- [Prática: coletar de uma API](../tutoriais/engenharia-fundamentos-coleta.md)
