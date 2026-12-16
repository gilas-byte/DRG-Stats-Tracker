<div align="center">

# DRG STATS TRACKER

**Every mission leaves a mark.**

Local save-file analytics for Deep Rock Galactic.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-D8A34A?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Python Tests](https://github.com/gilas-byte/DRG-Stats-Tracker/actions/workflows/tests.yml/badge.svg?branch=develop%2Fdrg-operations)](https://github.com/gilas-byte/DRG-Stats-Tracker/actions/workflows/tests.yml?query=branch%3Adevelop%2Fdrg-operations)
[![SQLite](https://img.shields.io/badge/SQLite-local%20storage-5B7183?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-D8A34A?style=flat-square)](LICENSE)

**🇺🇸 English** · [🇧🇷 Português](README.pt-BR.md)

[Features](#field-report) · [Getting started](#deployment) · [Development](#drg-operations)

<img src="media/dashboard.gif" alt="DRG Stats Tracker dashboard showing player statistics" width="90%">

</div>

> **Development branch — DRG Operations.** The current Streamlit tracker remains available here. Operations is a work in progress, not a released desktop application. For the existing tracker, see [main](https://github.com/gilas-byte/DRG-Stats-Tracker/tree/main).

## Field report

The game holds your stats. This project turns them into a history of your progress, directly from your own save file.

| Module | What you can track |
| :--- | :--- |
| **Bestiary** | Kills per species, including all 77 entries in the reference catalog |
| **Progression** | Kills, credits, rank and playtime across daily snapshots |
| **Overclocks** | Forged and missing overclocks by weapon, plus newly forged items |
| **Mission statistics** | Mission, class and other counters read from the current save |
| **Session changes** | Differences between the latest and previous stored snapshots |
| **Data export** | Searchable species table and CSV export |

<div align="center">
<img src="media/overclocks.gif" alt="Overclock completion and missing items by weapon" width="80%">
<p><sub>Overclock tracking in the current Streamlit dashboard.</sub></p>
</div>

No game modification. No third-party account required. The tracker reads the save and stores its history locally in SQLite.

## DRG Operations

A new direction for the project: make the underlying save reader more reliable before building a more capable desktop tracker.

| Status | Work |
| :--- | :--- |
| Implemented | Read-only save loading with metadata checks and retries |
| Implemented | Regression tests for the save reader and invalid save handling |
| Implemented | GitHub Actions testing on Windows and Linux, with Python 3.10 and 3.14 |
| In development | Stronger binary-format validation and parser tests |
| Planned | A desktop interface and expanded Operations features |

The existing dashboard, watcher and snapshot pipeline are still the working application. Planned features are not part of the current release.

## Deployment

**Requirements:** Python 3.10+, Git (for this development branch), and a DRG save.

```bash
git clone --branch develop/drg-operations https://github.com/gilas-byte/DRG-Stats-Tracker.git
cd DRG-Stats-Tracker
python snapshot.py
python -m pip install streamlit
python -m streamlit run dashboard.py
```

On Windows, you can also double-click `abrir_dashboard.bat` to install the dashboard dependencies and launch it.

Steam saves are discovered automatically from common Windows/Linux paths and Steam libraries. If discovery fails (including Game Pass/Microsoft Store saves), use the `DRG_SAVE` environment variable or supply the path manually:

```bash
python snapshot.py "/path/to/XXXXX_Player.sav"
```

<details>
<summary><b>Automatic capture while playing</b></summary>

On Windows:

1. Run `configurar_steam.bat` to copy the launch command.
2. Open DRG in Steam → Properties → General → Launch Options.
3. Paste the command and start the game.

<img src="media/steam-setup.gif" alt="Configuring Steam launch options for automatic snapshots" width="80%">

On Linux, run `python watcher.py` while playing.

The watcher captures a baseline and observes save changes. A snapshot is stored only when needed, retaining the latest state for each day.

</details>

<details>
<summary><b>First launch walkthrough</b></summary>

<img src="media/first-run.gif" alt="Launching the dashboard for the first time" width="80%">

</details>

> [!IMPORTANT]
> The existing ZIP updater (`atualizar.py` / `atualizar.bat`) downloads **main**, not DRG Operations. Do not use it to update this development checkout. Use Git to update this branch after preserving any local changes.

## Under the hood

The tracker follows a complete local data pipeline: extract binary save data, transform it into structured records, store history and visualize it.

<p align="center">
  <img src="media/data-pipeline.svg" alt="Data pipeline: DRG save → stable reader → GVAS parser → daily snapshot → SQLite → dashboard. Catalogs feed the parser; the watcher triggers snapshots; live save data also feeds the dashboard." width="100%">
</p>

| Component | Responsibility |
| :--- | :--- |
| [core/save_reader.py](core/save_reader.py) | Detect observed concurrent writes and retry reads |
| [drg_save_parser.py](drg_save_parser.py) | Decode Unreal Engine GVAS binary data |
| [snapshot.py](snapshot.py) | Save discovery, daily snapshots and historical records |
| [watcher.py](watcher.py) | Observe the save while playing |
| [dashboard.py](dashboard.py) | Charts, live save statistics and CSV export |
| [tests/](tests/) | Regression tests |
| [docs/](docs/) | Reverse-engineering notes and technical guides |

The reader's stability checks are best-effort; they do not guarantee an atomic save. Binary-format validation remains the parser's responsibility.

### Developer quickstart

The parser, save reader, snapshot and watcher use the Python standard library. Streamlit, pandas and Altair power the dashboard.

```bash
python -m unittest discover -s tests -v
```

### Reverse-engineering notes

- [GVAS and binary parsing explained from scratch (PT-BR)](docs/logica.md)
- [Technical guide (English)](docs/claude_public_en.md) · [Guia técnico (PT-BR)](docs/claude_public.md)
- [Mission statistics catalog extraction](tools/extract_mission_stats.md)

## Known limitations

- Cosmetic completion is an estimate; overclock counts are more reliable.
- Some enemy identifiers were inferred, including four ambiguous pairs with identical counts.
- Detailed overclock and mission statistics require access to the current save.
- Daily snapshots preserve the latest state, not a separate entry for every mission.
- Game Pass/Microsoft Store saves require manual configuration.
- This is an external tracker, not an in-game mod.

---

<div align="center">

**ROCK AND STONE!**

Independent, unofficial fan project. Not affiliated with Ghost Ship Games.<br>
Deep Rock Galactic and its assets belong to their respective owners.<br>
The tracker reads game saves locally without modifying them.

[MIT License](LICENSE)

</div>
