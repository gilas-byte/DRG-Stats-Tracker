<div align="center">

# DRG STATS TRACKER

**Toda missão deixa sua marca.**

Análise local de saves de Deep Rock Galactic.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-D8A34A?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Python Tests](https://github.com/gilas-byte/DRG-Stats-Tracker/actions/workflows/tests.yml/badge.svg?branch=develop%2Fdrg-operations)](https://github.com/gilas-byte/DRG-Stats-Tracker/actions/workflows/tests.yml?query=branch%3Adevelop%2Fdrg-operations)
[![SQLite](https://img.shields.io/badge/SQLite-armazenamento%20local-5B7183?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Licença: MIT](https://img.shields.io/badge/License-MIT-D8A34A?style=flat-square)](LICENSE)

[🇺🇸 English](README.md) · **🇧🇷 Português**

[Funcionalidades](#relatório-de-campo) · [Como rodar](#instalação) · [Desenvolvimento](#drg-operations)

<img src="media/dashboard.gif" alt="Dashboard do DRG Stats Tracker exibindo estatísticas do jogador" width="90%">

</div>

> **Branch de desenvolvimento — DRG Operations.** O tracker atual em Streamlit continua disponível aqui. Operations está em desenvolvimento e não é uma aplicação desktop lançada. Para o tracker existente, consulte a [main](https://github.com/gilas-byte/DRG-Stats-Tracker/tree/main).

## Relatório de campo

O jogo guarda suas estatísticas. Este projeto transforma esses dados em um histórico da sua evolução, diretamente do seu próprio save.

| Módulo | O que você pode acompanhar |
| :--- | :--- |
| **Bestiário** | Kills por espécie, incluindo as 77 entradas do catálogo de referência |
| **Evolução** | Kills, créditos, rank e tempo de jogo ao longo dos snapshots diários |
| **Overclocks** | Overclocks forjados e faltantes por arma, além dos recém-forjados |
| **Estatísticas de missões** | Contadores de missões, classes e outros dados lidos do save atual |
| **Comparativo** | Diferenças entre o último snapshot armazenado e o anterior |
| **Exportação de dados** | Tabela pesquisável de espécies e exportação em CSV |

<div align="center">
<img src="media/overclocks.gif" alt="Progresso de overclocks e itens faltantes por arma" width="80%">
<p><sub>Acompanhamento de overclocks no dashboard atual em Streamlit.</sub></p>
</div>

Sem modificar o jogo. Não é necessário criar uma conta em serviços de terceiros. O tracker lê o save e armazena seu histórico localmente em SQLite.

## DRG Operations

Uma nova direção para o projeto: tornar o leitor de saves mais confiável antes de construir um tracker desktop mais completo.

| Status | Trabalho |
| :--- | :--- |
| Implementado | Leitura do save sem modificá-lo, com verificação de metadados e novas tentativas de leitura |
| Implementado | Testes de regressão do leitor de saves e do tratamento de saves inválidos |
| Implementado | Testes no GitHub Actions em Windows e Linux, com Python 3.10 e 3.14 |
| Em desenvolvimento | Validação mais rigorosa do formato binário e testes do parser |
| Planejado | Interface desktop e expansão dos recursos de Operations |

O dashboard, o watcher e o pipeline de snapshots existentes continuam sendo a aplicação funcional. Os recursos planejados ainda não fazem parte da versão atual.

## Instalação

**Pré-requisitos:** Python 3.10+, Git (para esta branch de desenvolvimento) e um save de DRG.

```bash
git clone --branch develop/drg-operations https://github.com/gilas-byte/DRG-Stats-Tracker.git
cd DRG-Stats-Tracker
python snapshot.py
python -m pip install streamlit
python -m streamlit run dashboard.py
```

No Windows, também é possível executar `abrir_dashboard.bat` com um duplo clique para instalar as dependências e abrir o dashboard.

Os saves da Steam são localizados automaticamente nos caminhos comuns do Windows/Linux e nas bibliotecas da Steam. Se a detecção falhar (inclusive para saves do Game Pass/Microsoft Store), configure a variável de ambiente `DRG_SAVE` ou informe o caminho manualmente:

```bash
python snapshot.py "/caminho/XXXXX_Player.sav"
```

<details>
<summary><b>Captura automática enquanto você joga</b></summary>

No Windows:

1. Execute `configurar_steam.bat` para copiar o comando de inicialização.
2. Abra o DRG na Steam → Propriedades → Geral → Opções de inicialização.
3. Cole o comando e inicie o jogo.

<img src="media/steam-setup.gif" alt="Configuração das opções de inicialização da Steam para snapshots automáticos" width="80%">

No Linux, execute `python watcher.py` enquanto joga.

O watcher registra um estado inicial e observa alterações no save. Um snapshot é armazenado somente quando necessário, preservando o estado mais recente de cada dia.

</details>

<details>
<summary><b>Primeira execução</b></summary>

<img src="media/first-run.gif" alt="Abrindo o dashboard pela primeira vez" width="80%">

</details>

> [!IMPORTANT]
> O atualizador por ZIP existente (`atualizar.py` / `atualizar.bat`) baixa a **main**, não a DRG Operations. Não o utilize para atualizar esta cópia de desenvolvimento. Utilize o Git para atualizar esta branch após preservar suas alterações locais.

## Por dentro do projeto

O tracker segue um pipeline de dados inteiramente local: extrai os dados binários do save, transforma-os em registros estruturados, armazena o histórico e apresenta os resultados visualmente.

<p align="center">
  <img src="media/data-pipeline.pt-BR.svg" alt="Pipeline de dados: save do DRG → leitor estável → parser GVAS → snapshot diário → SQLite → painel. Os catálogos alimentam o parser, o watcher aciona snapshots e os dados atuais do save também alimentam o painel." width="100%">
</p>

| Componente | Responsabilidade |
| :--- | :--- |
| [core/save_reader.py](core/save_reader.py) | Detectar alterações concorrentes observáveis e repetir a leitura quando necessário |
| [drg_save_parser.py](drg_save_parser.py) | Decodificar dados binários no formato GVAS da Unreal Engine |
| [snapshot.py](snapshot.py) | Localização do save, snapshots diários e histórico |
| [watcher.py](watcher.py) | Monitorar o save enquanto você joga |
| [dashboard.py](dashboard.py) | Gráficos, estatísticas do save atual e exportação CSV |
| [tests/](tests/) | Testes de regressão |
| [docs/](docs/) | Notas de engenharia reversa e guias técnicos |

As verificações de estabilidade do leitor não garantem uma leitura atômica do save; elas detectam alterações observáveis. A validação do formato binário continua sendo responsabilidade do parser.

### Guia rápido para desenvolvedores

O parser, o leitor de saves, o snapshot e o watcher utilizam a biblioteca padrão do Python. O dashboard utiliza Streamlit, pandas e Altair.

```bash
python -m unittest discover -s tests -v
```

### Notas de engenharia reversa

- [GVAS e leitura binária explicados do zero (PT-BR)](docs/logica.md)
- [Guia técnico (inglês)](docs/claude_public_en.md) · [Guia técnico (PT-BR)](docs/claude_public.md)
- [Extração do catálogo de estatísticas de missões](tools/extract_mission_stats.md)

## Limitações conhecidas

- O progresso de cosméticos é uma estimativa; as contagens de overclocks são mais confiáveis.
- Alguns identificadores de inimigos foram inferidos, incluindo quatro pares ambíguos com contagens idênticas.
- Os detalhes de overclocks e estatísticas de missões exigem acesso ao save atual.
- Os snapshots diários preservam o estado mais recente, não um registro separado de cada missão.
- Os saves do Game Pass/Microsoft Store exigem configuração manual.
- Esta é uma ferramenta externa, não um mod do jogo.

---

<div align="center">

**ROCK AND STONE!**

Projeto independente e não oficial, sem afiliação com a Ghost Ship Games.<br>
Deep Rock Galactic e seus ativos pertencem aos seus respectivos proprietários.<br>
O tracker lê os saves localmente, sem modificá-los.

[Licença MIT](LICENSE)

</div>
