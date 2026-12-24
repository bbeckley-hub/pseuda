<div align="center">

<img src="images/pseuda_banner.png" alt="PSEUDA banner" width="100%">

# 💧 PSEUDA

**Pseudomonas aeruginosa Surveillance, Epidemiology & Unified Data Atlas**

*One database. Every typing module. Every genome geolocated. Every interface, web and terminal.*

[![Live Site](https://img.shields.io/badge/🌐_Live_Site-d4af37?style=for-the-badge)](https://argus-db.org/pseuda/)
[![Site Build](https://img.shields.io/badge/Site_Build-v0.3.1-2ea043?style=for-the-badge)](#)
[![CLI](https://img.shields.io/badge/CLI-v0.2.0-0ea5e9?style=for-the-badge)](https://pypi.org/project/pseuda-cli/)
[![Genomes](https://img.shields.io/badge/Genomes-59,409-blue?style=for-the-badge)](#)
[![Metadata](https://img.shields.io/badge/Metadata-59,404-blue?style=for-the-badge)](#)
[![Typed_Genomes](https://img.shields.io/badge/Typed_Genomes-59,409-orange?style=for-the-badge)](#)
[![MLST_Types](https://img.shields.io/badge/MLST_Types-3,183-purple?style=for-the-badge)](#)
[![O_Serotypes](https://img.shields.io/badge/O_Serotypes-13-purple?style=for-the-badge)](#)
[![SRA_Genomes](https://img.shields.io/badge/SRA-17,143-0891b2?style=for-the-badge)](#)
[![AMR_Genes](https://img.shields.io/badge/AMR_Genes-93-red?style=for-the-badge)](#)
[![Virulence_Genes](https://img.shields.io/badge/Virulence_Genes-52-red?style=for-the-badge)](#)
[![Plasmid_Replicons](https://img.shields.io/badge/Replicons-78-red?style=for-the-badge)](#)
[![Countries](https://img.shields.io/badge/Countries-118-0ea5e9?style=for-the-badge)](#)
[![Part of ARGUS](https://img.shields.io/badge/Part%20of-ARGUS-0a1628?style=for-the-badge)](https://argus-db.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[**🏠 Home**](https://argus-db.org/pseuda/) ·
[**🧫 MLST**](https://argus-db.org/pseuda/pages/mlst.html) ·
[**🧫 PAST**](https://argus-db.org/pseuda/pages/past.html) ·
[**🧬 MASTER**](https://argus-db.org/pseuda/pages/master.html) ·
[**💊 AMR**](https://argus-db.org/pseuda/pages/amr.html) ·
[**🦠 Virulence**](https://argus-db.org/pseuda/pages/vir.html) ·
[**🧬 Plasmids**](https://argus-db.org/pseuda/pages/plasmid.html) ·
[**📈 Trends**](https://argus-db.org/pseuda/trends.html) ·
[**⚖️ Compare**](https://argus-db.org/pseuda/compare.html) ·
[**🌍 Geography**](https://argus-db.org/pseuda/geography.html) ·
[**📊 Statistics**](https://argus-db.org/pseuda/statistics.html) ·
[**🧭 Lineages**](https://argus-db.org/pseuda/lineages.html) ·
[**📥 Downloads**](https://argus-db.org/pseuda/downloads.html) ·
[**⌨️ CLI Manual**](https://argus-db.org/pseuda/manual.html) ·
[**ℹ️ About**](https://argus-db.org/pseuda/about.html)

</div>

---

## 🚨 The Problem: *P. aeruginosa* Genomic Data Is Public, but Retrieval Is Still Manual

Public *Pseudomonas aeruginosa* assemblies, metadata, typing results, and gene annotations are spread across multiple sources. A routine surveillance query can require downloading several tables, reconciling accessions, fixing column names, and handling missing metadata before an accession list can be produced.

PSEUDA removes that friction by providing one queryable resource for:

- genome metadata and assembly QC;
- Pasteur MLST and PAST O-serotyping;
- AMR genes, virulence factors, and plasmid replicons;
- geography, source, host, collection year, and sequencing platform;
- SRA run, experiment, and sample identifiers;
- accession, BioSample, BioProject, and SRA exports through the web interface or CLI.

> **The core deliverable is accession retrieval — with the metadata needed to interpret it.**

---

## 💡 The Solution: PSEUDA

**PSEUDA** is available as both:

| Interface | Resource | Best for |
|---|---|---|
| **Web atlas** | [argus-db.org/pseuda](https://argus-db.org/pseuda/) | Interactive exploration, filtering, comparison, and one-click NCBI links |
| **PSEUDA-CLI** | [`pseuda-cli`](https://github.com/bbeckley-hub/pseuda-cli) | Scripted queries, offline work, reproducible pipelines, and bulk exports |

The current site build provides:

- **59,404 metadata-indexed genomes**;
- **59,409 accessions in the MLST/PAST/master union**;
- **57,089 genomes with an assigned MLST ST**;
- **55,778 genomes with an assigned PAST O-serotype**;
- AMR, virulence, and plasmid-replicon layers;
- **17,143 genomes with SRA run identifiers**.

The typing/master union contains five more accessions than the metadata table because some typed accessions have no metadata row. They are retained as typing-only rows rather than silently discarded.

---

## 🆕 What's New in Site v0.3.1

### ⌨️ PSEUDA-CLI v0.2.0 is available

The terminal interface is now available through **PyPI and Docker**, with uv and pipx install methods as well. The Bioconda command is shown for use once the recipe merge lands.

```bash
# PyPI
pip install pseuda-cli

# uv
uv tool install pseuda-cli

# pipx
pipx install pseuda-cli

# Docker
docker pull bbeckleyhub/pseuda-cli:latest
docker run --rm bbeckleyhub/pseuda-cli:latest --version

# Bioconda — available after the recipe merge
conda install -c bioconda pseuda-cli
```

CLI v0.2.0 adds:

- `--has-sra` filtering;
- `--format sra` exports using `_sra_runs.txt`;
- sorted, deduplicated SRA, BioSample, and BioProject lists;
- multi-format output such as `tsv,accession,sra,biosample,bioproject`;
- JSON config support for list-valued filters and formats.

The CLI data release is **v1.2.0**. Its master table contains **59,409 rows × 46 columns**, including `sra_run`, `sra_experiment`, and `sra_sample`.

### 🧬 Typing coverage has expanded

| Metric | Current value |
|---|---:|
| MLST/PAST master union | **59,409** |
| MLST assigned | **57,089 (96.1%)** |
| PAST assigned | **55,778 (93.9%)** |
| Both ST and O assigned | **53,748 (90.5%)** |
| Unique assigned MLST STs | **3,183** |
| Unique PAST O-serotypes | **13** |
| Top ST | **ST235 — 3,674 genomes** |
| Top O-serotype | **O6 — 13,346 genomes** |
| Top ST × O combination | **ST235 · O11 — 3,453 genomes** |

The raw MLST table has 3,184 distinct labels when `UNKNOWN` is included; the assigned-ST count is 3,183.

### 📥 SRA raw-read identifiers are integrated

The current master data includes SRA run, experiment, and sample fields. **17,143 genomes (28.9%)** have SRA run identifiers available for raw-read retrieval.

```bash
pseuda --has-sra --count
# 17,143

pseuda --st 235 --format sra -o st235
# writes st235_sra_runs.txt
```

### 💊 Gene and plasmid layers are updated

| Layer | Genomes covered | Frequency-table entries | Long-table rows |
|---|---:|---:|---:|
| AMR | **44,321** | **93** | **273,358** |
| Virulence | **44,330** | **52** | **1,583,472** |
| Plasmid replicons | **4,507** | **78** | **4,892** |

### 🌐 Web features retained and extended

- Clickable NCBI links on retrieval pages;
- searchable Geography filters and raw-source display;
- chunked JSON loading for large tables;
- Trends, Compare, Lineages, Statistics, and Plasmids pages;
- incremental gene and plasmid mergers;
- accession, TSV, CSV, JSON, BioSample, BioProject, and SRA exports.

---

## 🌍 The Scale: Why This Matters

| Metric | Current value |
|---|---:|
| Metadata-indexed genomes | **59,404** |
| MLST/PAST/master union | **59,409** |
| MLST assigned | **57,089 (96.1%)** |
| PAST assigned | **55,778 (93.9%)** |
| Both ST and O assigned | **53,748 (90.5%)** |
| Unique assigned MLST STs | **3,183** |
| Unique PAST O-serotypes | **13** |
| Countries represented | **118** |
| Source categories | **22** |
| Collection-year range | **1900–2026** |
| CheckM-pass genomes | **22,631 (38.1%)** |
| Genomes with RefSeq equivalents | **17,754 (29.9%)** |
| Genomes with SRA run IDs | **17,143 (28.9%)** |
| Top MLST | **ST235 — 3,674 (6.2%)** |
| Top O-serotype | **O6 — 13,346** |
| Second O-serotype | **O11 — 13,148** |
| O6 + O11 assigned genomes | **26,494 (47.5% of assigned O)** |
| Top ST × O combination | **ST235 · O11 — 3,453** |
| Carbapenemase genomes | **20,498** |
| High-risk-clone genomes | **9,368** |
| AMR-annotated genomes | **44,321** |
| Virulence-annotated genomes | **44,330** |
| Plasmid-replicon genomes | **4,507** |

PSEUDA is not yet a fully annotated resource for every public genome. It is a **complete metadata backbone with an expanded typing layer and gene results for the annotated subsets**.

Absence of an MLST, O-serotype, AMR, virulence, plasmid, or SRA result does **not** necessarily mean biological absence. It may mean the genome has not yet been processed or the source record lacks that field.

---

## 👁️ Part of the ARGUS Family

PSEUDA is the *Pseudomonas aeruginosa* member of **ARGUS**, a family of independent, open genomic surveillance resources dedicated to WHO priority ESKAPE pathogens.

**🏛️ ARGUS umbrella:** [**argus-db.org**](https://argus-db.org/)

| Resource | Pathogen | Status |
|---|---|---|
| 🦖 **SAURUS** | *Staphylococcus aureus* | ✅ live |
| 🌑 **ECLIPSE** | *Escherichia coli* | 🚧 in progress |
| 🌊 **ABYSS** | *Acinetobacter baumannii* | 🚧 in progress |
| 🏆 **KLEOS** | *Klebsiella pneumoniae* | 📋 planned |
| 💧 **PSEUDA** | *Pseudomonas aeruginosa* | ✅ web + CLI |
| 👑 **EMPIRE** | *Enterococcus faecium* | 📋 planned |
| 🌀 **ENTROPY** | *Enterobacter* spp. | 📋 planned |

Every sibling shares the same architecture: static web output, accession-first retrieval, and reproducible generators.

---

## 🎯 Project Goal

PSEUDA is being built incrementally toward complete typing and annotation of public *P. aeruginosa* genomes:

| Milestone | Scope | Status |
|---|---|---|
| **v0.1** | Initial metadata index, first typed batch, AMR/virulence integration, static site | ✅ done |
| **v0.2** | Typing expansion, plasmid module, interactive analysis pages, chunked data, NCBI links | ✅ done |
| **v0.3** | Site v0.3.1, CLI v0.2.0, expanded MLST/PAST coverage, SRA identifiers and exports | 🚧 current |
| **v0.4** | Additional typing schemes, phage and mobile-element context, deeper population structure | 📋 planned |
| **v1.0** | Comprehensive public-genome coverage and frozen versioned release | 🎯 target |

---

## ✨ Features

### 🌐 Web atlas

- MLST, PAST, MASTER, AMR, Virulence, and Plasmids explorers;
- live search, filters, gene chips, and Match ANY / Match ALL;
- ST × O-serotype matrix and high-risk-clone flags;
- Trends, Compare, Lineages, Geography, and Statistics pages;
- chunked JSON loading for large result tables;
- clickable NCBI accession, BioSample, BioProject, and WGS links;
- accession, TSV, CSV, JSON, BioSample, BioProject, and SRA exports;
- downloadable gzipped TSV bundle and complete archive.

### ⌨️ PSEUDA-CLI

- Pasteur ST and PAST O-serotype queries;
- country, continent, region, source, host, year, super-group, and platform filters;
- AMR, virulence, plasmid, and acquired-carbapenemase filters;
- Boolean comma-OR and `--not-*` exclusions;
- assembly and CheckM quality filters;
- `--has-sra` raw-read filtering;
- accession, TSV, CSV, JSON, SRA, BioSample, and BioProject exports;
- multi-format output and JSON config files;
- offline data installation with SHA256 verification.

---

## 🚀 Quick Start

### 🌐 Run the web site locally

```bash
git clone https://github.com/bbeckley-hub/pseuda.git
cd pseuda/docs
python3 -m http.server 8000
```

Open:

```text
http://localhost:8000/
```

> **HTTP is required.** Chunked pages use `fetch()` to load JSON, which browsers block from `file://` URLs.

### ⌨️ Install PSEUDA-CLI

```bash
# PyPI
pip install pseuda-cli

# uv
uv tool install pseuda-cli

# pipx
pipx install pseuda-cli

# Docker
docker pull bbeckleyhub/pseuda-cli:latest

# Bioconda — after the recipe merge
conda install -c bioconda pseuda-cli
```

Verify the installation:

```bash
pseuda --version
pseuda --st 235 --count
# 3,674

pseuda --has-sra --count
# 17,143
```

Export a complete result set:

```bash
pseuda --st 235 --format tsv,accession,sra,biosample,bioproject -o st235_results
```

This writes:

```text
st235_results.tsv
st235_results.txt
st235_results_sra_runs.txt
st235_results_biosamples.txt
st235_results_bioprojects.txt
```

### Example web workflows

**O11 clinical isolates carrying carbapenemases:**

1. Open the **PAST** page.
2. Filter `O-serotype = O11`.
3. Add the desired source and metadata filters.
4. Apply the AMR/carbapenemase layer.
5. Export accessions or click through to NCBI.

**ST235 · O11 genomes:**

1. Open the **MASTER** page.
2. Filter `MLST = ST235`.
3. Filter `O-serotype = O11`.
4. Inspect geography, source, host, year, QC, and SRA fields.
5. Export the accession list.

The current build contains **3,453 ST235 · O11 genomes**.

Feed an exported list to NCBI:

```bash
datasets download genome accession --inputfile accessions.txt --filename genomes.zip
```

---

## 🧪 Build Pipeline

The site is generated by a reproducible, dependency-ordered Python pipeline:

```bash
cd merged
python3 build_all.py            # full build
python3 build_all.py --check    # build twice + compare generated pages
```

The runner coordinates the comparison feed, landing page, typing pages, gene pages, Trends, Compare, Geography, Statistics, Lineages, Downloads, CLI Manual, and About page.

`--check` is the release gate: all steps must complete and generated pages must be identical across repeated builds.

### Manual regeneration

```bash
python3 merged/build_compare_data.py
python3 merged/generate_index.py
python3 merged/generate_mlst.py
python3 merged/generate_past.py
python3 merged/generate_master.py
python3 merged/generate_gene_page.py
python3 merged/generate_trends.py
python3 merged/generate_compare.py
python3 merged/generate_geography.py
python3 merged/generate_statistics.py
python3 merged/generate_lineages.py
python3 merged/generate_downloads.py
python3 merged/generate_manual.py
python3 merged/generate_about.py
```

### Incremental data workflow

```bash
# 1. Type new genomes → results land in batches/batch_N/
# 2. Merge only new accessions
python3 merged/merge_genes.py
python3 merged/merge_plasmids.py

# 3. Archive or delete processed batch files
# 4. Rebuild the site
python3 merged/build_all.py
```

---

## 📁 Repository Structure

```text
pseuda/
├── README.md
├── LICENSE
├── images/                        # banner and repository assets
├── docs/                          # generated static site
│   ├── index.html                 # landing page
│   ├── trends.html                # temporal trends
│   ├── compare.html               # group comparison
│   ├── geography.html             # geography, source, host, year, QC
│   ├── statistics.html            # cross-tabulated statistics
│   ├── lineages.html              # top-ST clone explorer
│   ├── downloads.html             # downloadable data bundle
│   ├── manual.html                # PSEUDA-CLI manual
│   ├── about.html                 # project background
│   ├── assets/                    # shared site assets
│   ├── data/                      # downloadable tables and JSON chunks
│   └── pages/                     # retrieval pages and chunked JSON
└── merged/                        # merge pipeline and site generators
    ├── build_all.py               # full build + --check gate
    ├── build_compare_data.py
    ├── generate_index.py
    ├── generate_mlst.py
    ├── generate_past.py
    ├── generate_master.py
    ├── generate_gene_page.py
    ├── generate_trends.py
    ├── generate_compare.py
    ├── generate_geography.py
    ├── generate_statistics.py
    ├── generate_lineages.py
    ├── generate_downloads.py
    ├── generate_manual.py
    ├── generate_about.py
    ├── merge_metadata.py
    ├── merge_genes.py
    ├── merge_plasmids.py
    └── *.tsv                      # merged analysis-ready tables
```

`merged/` contains the local pipeline and is not part of the public static site.

---

## 🧬 Data Status

PSEUDA separates coverage into explicit layers:

| Layer | Meaning |
|---|---|
| **Metadata-indexed** | Genome has a metadata record |
| **MLST/PAST typed** | Genome has an MLST and/or PAST result |
| **Gene-annotated** | Genome has AMR, virulence, and/or plasmid results |
| **SRA-linked** | Genome has SRA run, experiment, or sample identifiers |

### Current downloadable tables

| File | Rows | Coverage |
|---|---:|---:|
| `metadata.tsv.gz` | **59,404** | Full metadata index |
| `mlst_all.tsv.gz` | **59,409** | Pasteur MLST |
| `past_all.tsv.gz` | **59,409** | PAST O-serotype |
| `amr_all.tsv.gz` | **273,358** | 44,321 genomes |
| `amr_gene_freq.tsv.gz` | **93** | AMR frequency table |
| `vir_all.tsv.gz` | **1,583,472** | 44,330 genomes |
| `vir_gene_freq.tsv.gz` | **52** | Virulence frequency table |
| `plasmid_all.tsv.gz` | **4,892** | 4,507 genomes |
| `plasmid_gene_freq.tsv.gz` | **78** | Plasmid frequency table |

The web download bundle contains **10 data files, 2,099,571 total rows, and a 10.5 MB archive**.

The separate **PSEUDA-CLI data release v1.2.0** contains **13 files** and a **46-column master table** with SRA fields.

---

## 📚 Citation

If you use PSEUDA, please cite the resource, the underlying metadata sources, and the typing tools.

> **Beckley B.** PSEUDA: *Pseudomonas aeruginosa* Surveillance, Epidemiology & Unified Data Atlas — an interactive web resource and command-line interface for metadata, typing, gene-based genome retrieval, and SRA-linked surveillance in *Pseudomonas aeruginosa*. 2026.

Additional resources:

- [PSEUDA web atlas](https://argus-db.org/pseuda/)
- [PSEUDA-CLI repository](https://github.com/bbeckley-hub/pseuda-cli)
- [PSEUDA data release v1.2.0](https://github.com/bbeckley-hub/argus-data/releases/tag/pseuda-data-v1.2.0)
- CLI data bundle SHA256: `08bc611f551302f3880b365f29323fe8eda2deaf6e16e42fc6d0d6b38c70b281`

---

## 🤝 Contributing

We welcome:

- 🐛 bug reports;
- 💡 feature suggestions;
- 🧬 data corrections;
- 📊 new metadata sources;
- 🌍 geographic crosswalks and country-name normalization;
- 🧪 new typing or gene-annotation modules.

Please keep generated pages self-contained, preserve the shared visual style, and ensure that `python3 merged/build_all.py --check` passes before submitting a release.

---

## 📄 License

**MIT License** — free to use, modify, and redistribute. Attribution appreciated.

See [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with 🧬 as part of ARGUS**

*Turning fragmented Pseudomonas aeruginosa genomic data into coherent surveillance.*

[**🏠 PSEUDA**](https://argus-db.org/pseuda/) ·
[**👁️ ARGUS**](https://argus-db.org/) ·
[**🦖 SAURUS**](https://saurus-db.org/) ·
[**⌨️ PSEUDA-CLI**](https://github.com/bbeckley-hub/pseuda-cli)

**[⭐ Star this repo](https://github.com/bbeckley-hub/pseuda)** if you find it useful.

</div>
