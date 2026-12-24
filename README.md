<h1 align="center">
  <img src="assets/banner.png" alt="Awesome Bio Agent Skills by BioTender" width="100%">
</h1>

<p align="center">Find AI agent skills for biomedical research.</p>

<!-- summary:start -->

<p align="center">
  <strong>1,690</strong>&nbsp;local&nbsp;folders&nbsp;·&nbsp;<strong>77</strong>&nbsp;external&nbsp;entries
  &emsp; <strong>17</strong>&nbsp;topics&nbsp;·&nbsp;<a href="#sources"><strong>43</strong>&nbsp;sources</a>
</p>

<!-- summary:end -->

<p align="center">
  <a href="https://www.biotender.online/skills/"><strong>Search&nbsp;online</strong></a> &emsp;
  <a href="#browse-by-topic">Browse&nbsp;topics</a> &emsp;
  <a href="#quick-start">Quick&nbsp;start</a> &emsp;
  <a href="bioskill_index_v4.csv">CSV&nbsp;index</a> &emsp;
  <a href="docs/zh-CN.md"><strong>中文指南</strong></a>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://www.npmjs.com/package/bioskill"><img src="https://img.shields.io/npm/v/bioskill?label=bioskill&amp;color=087f83" alt="bioskill on npm"></a>
  <a href="https://github.com/BioTender-max/awesome-bio-agent-skills/stargazers"><img src="https://img.shields.io/github/stars/BioTender-max/awesome-bio-agent-skills?style=flat&amp;color=17698e" alt="GitHub stars"></a>
</p>

## Quick Start

Open a skill to read the instructions your agent will follow.

| Research task                                 | Open a skill                                                                   |
| --------------------------------------------- | ------------------------------------------------------------------------------ |
| Verify citations and export BibTeX            | [Citation management](skills/kdense/citation-management/SKILL.md)              |
| Check figure labels, color and layout         | [Figure style](skills/claude-science/figure-style/SKILL.md)                    |
| Review a project before sharing data and code | [Reproducibility checklist](skills/labclaw/reproducibility-checklist/SKILL.md) |

**Preview the installation** from your project directory with [bioskill](https://github.com/BioTender-max/bioskill) and Node.js 18 or newer.

```sh
npx bioskill install kdense/citation-management --target generic --dry-run
```

The first run downloads the catalog from `main`. Review the skill and its scripts, then remove `--dry-run` to install it under `./skills/`.

<details>
<summary><strong>Search the full catalog offline</strong> · Python 3.9+</summary>

Run these commands from a local checkout. The search reads the CSV, includes external links and needs no extra packages.

```sh
python3 scripts/search_catalog.py --category literature citation
python3 scripts/search_catalog.py --external --source bioconductor
python3 scripts/search_catalog.py --category research-data metadata --json
```

Use `--source` to see alternate paths for the same skill. The [catalog guide](docs/CATALOG.md) explains filtering, aliases and pinned versions.

</details>

<details>
<summary><strong>Find bundled skills and refresh the CLI cache</strong></summary>

```sh
npx bioskill search citation
npx bioskill list --category literature
npx bioskill sync
```

The CLI installs bundled folders only. Two skills with the same folder name share an installation destination, even when their sources differ. Choose one per project or give each a separate `--dir`.

</details>

## Browse by Topic

Open a topic to compare skills by source and access requirements. For a sequence of tasks, see the [seven analysis scenarios](docs/ROADMAP.md).

<!-- topics:start -->

| Topic                                                              | Local | External |
| ------------------------------------------------------------------ | ----- | -------- |
| [Literature and Scientific Writing](docs/catalog/literature.md)    | 52    | 14       |
| [Research Data and Reproducibility](docs/catalog/research-data.md) | 6     | 11       |
| [Genomics](docs/catalog/genomics.md)                               | 518   | 3        |
| [Proteomics](docs/catalog/proteomics.md)                           | 166   | 5        |
| [Single-Cell Analysis](docs/catalog/single-cell.md)                | 143   | 1        |
| [Biology and AI](docs/catalog/biology-other.md)                    | 222   | 3        |
| [Clinical and Medical](docs/catalog/clinical.md)                   | 148   | 15       |
| [Transcriptomics](docs/catalog/transcriptomics.md)                 | 91    | 0        |
| [Database Query](docs/catalog/database-query.md)                   | 47    | 2        |
| [Multi-Omics Integration](docs/catalog/multi-omics.md)             | 65    | 0        |
| [Bioinformatics Utilities](docs/catalog/bioinformatics-general.md) | 87    | 9        |
| [Visualization](docs/catalog/visualization.md)                     | 50    | 5        |
| [Workflow Orchestration](docs/catalog/workflow.md)                 | 42    | 6        |
| [Epigenomics](docs/catalog/epigenomics.md)                         | 19    | 0        |
| [Pathway Analysis](docs/catalog/pathway.md)                        | 15    | 0        |
| [Metagenomics](docs/catalog/metagenomics.md)                       | 9     | 0        |
| [Protein Design](docs/catalog/protein-design.md)                   | 10    | 3        |

<!-- topics:end -->

**Local** folders are included in this repository. Check their dependencies before use. **External** links open a specific version of a skill or collection. The [external directory](docs/EXTERNAL.md) includes license links and setup notes.

## Coverage

<!-- coverage:start -->

The CSV lists all 1,706 local paths, including 16 aliases. Topic pages count identical folders once. The CLI lists 1,705 paths because it skips the parent hub. Of the local entries, 28 require upstream files.

<!-- coverage:end -->

See the [OmicsClaw setup notes](skills/omicsclaw/README.md) for the required files. Claude Science entries come from a community snapshot. Each NVIDIA BioNeMo collection counts as one external entry.

**December 2026** · [50 additions with Chinese annotations](docs/2026-12-additions.zh-CN.md) covering literature review, research data, clinical reporting and research software.

## Sources

<!-- sources:start -->

<details>
<summary><strong>Browse all 43 source repositories</strong></summary>

Local counts include aliases to preserve each source’s original paths.

| Source                                                                                                        | Local | External | Notes                                                                    |
| ------------------------------------------------------------------------------------------------------------- | ----- | -------- | ------------------------------------------------------------------------ |
| [GPTomics/bioSkills](https://github.com/GPTomics/bioSkills)                                                   | 536   | 0        | Upstream archived · [Browse files](skills/bioskills/)                    |
| [FreedomIntelligence/OpenClaw-Medical-Skills](https://github.com/FreedomIntelligence/OpenClaw-Medical-Skills) | 359   | 0        | [Browse files](skills/openclaw/)                                         |
| `jaechang-hits/SciAgent-Skills`                                                                               | 154   | 0        | Upstream unavailable · [Browse files](skills/sciagent/)                  |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)                   | 102   | 2        | [Browse files](skills/kdense/) · [View links](docs/EXTERNAL.md#kdense)   |
| `CUHK-AIM-Group/NeuroClaw`                                                                                    | 86    | 0        | Upstream unavailable · [Browse files](skills/neuroclaw/)                 |
| [ClawBio/ClawBio](https://github.com/ClawBio/ClawBio)                                                         | 63    | 3        | [Browse files](skills/clawbio/) · [View links](docs/EXTERNAL.md#clawbio) |
| [wu-yc/LabClaw](https://github.com/wu-yc/LabClaw)                                                             | 59    | 0        | [Browse files](skills/labclaw/)                                          |
| [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw)                                             | 57    | 0        | [Browse files](skills/drugclaw/)                                         |
| [ChrisLou-bioinfo/nobel-medicine-minds](https://github.com/ChrisLou-bioinfo/nobel-medicine-minds)             | 55    | 0        | [Browse files](skills/nobel/)                                            |
| [zongtingwei/Bioclaw_Skills_Hub](https://github.com/zongtingwei/Bioclaw_Skills_Hub)                           | 46    | 0        | [Browse files](skills/bioclaw_hub/)                                      |
| [Runchuan-BU/BioClaw](https://github.com/Runchuan-BU/BioClaw)                                                 | 37    | 0        | [Browse files](skills/bioclaw/)                                          |
| [JimLiu/science-skills](https://github.com/JimLiu/science-skills)                                             | 29    | 0        | [Browse files](skills/claude-science/)                                   |
| [fmschulz/omics-skills](https://github.com/fmschulz/omics-skills)                                             | 29    | 0        | [Browse files](skills/omics/)                                            |
| [TianGzlab/OmicsClaw](https://github.com/TianGzlab/OmicsClaw)                                                 | 28    | 0        | Requires upstream · [Browse files](skills/omicsclaw/)                    |
| [adaptyvbio/protein-design-skills](https://github.com/adaptyvbio/protein-design-skills)                       | 21    | 0        | [Browse files](skills/adaptyv/)                                          |
| [aristoteleo/PantheonOS](https://github.com/aristoteleo/PantheonOS)                                           | 18    | 0        | [Browse files](skills/pantheon/)                                         |
| [EvoScientist/EvoSkills](https://github.com/EvoScientist/EvoSkills)                                           | 13    | 0        | [Browse files](skills/evoskills/)                                        |
| [xjtulyc/MedgeClaw](https://github.com/xjtulyc/MedgeClaw)                                                     | 7     | 0        | [Browse files](skills/medgeclaw/)                                        |
| [zamushwani/biomedical-ai-skills](https://github.com/zamushwani/biomedical-ai-skills)                         | 4     | 0        | [Browse files](skills/zamushwani/)                                       |
| [BioTender-max/awesome-bio-agent-skills](https://github.com/BioTender-max/awesome-bio-agent-skills)           | 2     | 0        | [Browse files](skills/bio-agent-skills-hub/)                             |
| [ArcInstitute/SRAgent](https://github.com/ArcInstitute/SRAgent)                                               | 1     | 0        | [Browse files](skills/sragent/)                                          |
| [NVIDIA-BioNeMo/bionemo-agent-toolkit](https://github.com/NVIDIA-BioNeMo/bionemo-agent-toolkit)               | 0     | 17       | [View links](docs/EXTERNAL.md#bionemo)                                   |
| [Bioconductor/ai-agent-skills](https://github.com/Bioconductor/ai-agent-skills)                               | 0     | 5        | [View links](docs/EXTERNAL.md#bioconductor)                              |
| [healthvietnam/healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com)                         | 0     | 5        | [View links](docs/EXTERNAL.md#healthvietnam)                             |
| [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)                     | 0     | 5        | [View links](docs/EXTERNAL.md#kalaris)                                   |
| [sagirimo/BioDSH](https://github.com/sagirimo/BioDSH)                                                         | 0     | 4        | [View links](docs/EXTERNAL.md#biodsh)                                    |
| [cqframework/cqf-skills](https://github.com/cqframework/cqf-skills)                                           | 0     | 4        | [View links](docs/EXTERNAL.md#cqframework)                               |
| [FAIR4AI-Bio/evaluator](https://github.com/FAIR4AI-Bio/evaluator)                                             | 0     | 4        | [View links](docs/EXTERNAL.md#fair4ai-bio)                               |
| [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills)                                           | 0     | 4        | [View links](docs/EXTERNAL.md#medsci)                                    |
| [seqeralabs/nextflow-plugin](https://github.com/seqeralabs/nextflow-plugin)                                   | 0     | 4        | [View links](docs/EXTERNAL.md#nextflow)                                  |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed)                                             | 0     | 3        | [View links](docs/EXTERNAL.md#openmed)                                   |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)                                       | 0     | 2        | [View links](docs/EXTERNAL.md#nature-skills)                             |
| [salikkhann/openmedskills](https://github.com/salikkhann/openmedskills)                                       | 0     | 2        | [View links](docs/EXTERNAL.md#openmedskills)                             |
| [RConsortium/pharma-skills](https://github.com/RConsortium/pharma-skills)                                     | 0     | 2        | [View links](docs/EXTERNAL.md#pharma-skills)                             |
| [posit-dev/skills](https://github.com/posit-dev/skills)                                                       | 0     | 2        | [View links](docs/EXTERNAL.md#posit)                                     |
| [drarunmitra/research-skills](https://github.com/drarunmitra/research-skills)                                 | 0     | 2        | [View links](docs/EXTERNAL.md#research-skills)                           |
| [kaider22/clinical-research-toolkit](https://github.com/kaider22/clinical-research-toolkit)                   | 0     | 1        | [View links](docs/EXTERNAL.md#clinical-research-toolkit)                 |
| [dandi/dandi-skills](https://github.com/dandi/dandi-skills)                                                   | 0     | 1        | [View links](docs/EXTERNAL.md#dandi)                                     |
| [leexrisy/dsh-plugin-medical-literature](https://github.com/leexrisy/dsh-plugin-medical-literature)           | 0     | 1        | [View links](docs/EXTERNAL.md#dsh-literature)                            |
| [MicrosoftDocs/Agent-Skills](https://github.com/MicrosoftDocs/Agent-Skills)                                   | 0     | 1        | [View links](docs/EXTERNAL.md#microsoft-health)                          |
| [dermatologist/pyomop](https://github.com/dermatologist/pyomop)                                               | 0     | 1        | [View links](docs/EXTERNAL.md#pyomop)                                    |
| [ToruOkadaOi/retraction_api](https://github.com/ToruOkadaOi/retraction_api)                                   | 0     | 1        | [View links](docs/EXTERNAL.md#retraction-api)                            |
| [cyanheads/zenodo-mcp-server](https://github.com/cyanheads/zenodo-mcp-server)                                 | 0     | 1        | [View links](docs/EXTERNAL.md#zenodo)                                    |

</details>

<!-- sources:end -->

## About BioTender

[BioTender](https://www.biotender.online/) covers AI in biology, research software and scientific agents. Meet the [team](https://www.biotender.online/about/) or explore the [Scholar Program](https://www.biotender.online/scholar-program.html).

To add a skill or flag a broken link, see [Contributing](contributing.md). BioTender's editorial material is available under [CC0](LICENSE). Third-party skills retain their own terms, including the [Apache-2.0 license for deep-research-adapted](skills/bio-agent-skills-hub/deep-research-adapted/LICENSE).

## Star History

[![Star history](https://api.star-history.com/svg?repos=BioTender-max/awesome-bio-agent-skills&type=Date)](https://star-history.com/#BioTender-max/awesome-bio-agent-skills&Date)
