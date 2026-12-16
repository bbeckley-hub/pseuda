<div align="center">

<img src="images/pseuda_banner.png" alt="PSEUDA banner" width="100%">

# 💧 PSEUDA

**Pseudomonas aeruginosa Surveillance, Epidemiology & Unified Data Atlas**

*One database. Every typing module. Every genome geolocated. Every interface, web and terminal.*

[![Live Site](https://img.shields.io/badge/🌐_Live_Site-d4af37?style=for-the-badge)](https://argus-db.org/pseuda/)
[![Site Build](https://img.shields.io/badge/Site_Build-v0.2.2-2ea043?style=for-the-badge)](#)
[![Genomes](https://img.shields.io/badge/Genomes-59,404-blue?style=for-the-badge)](#)
[![Typed_Genomes](https://img.shields.io/badge/Typed_Genomes-44,873-orange?style=for-the-badge)](#)
[![MLST_Types](https://img.shields.io/badge/MLST_Types-2,857-purple?style=for-the-badge)](#)
[![O_Serotypes](https://img.shields.io/badge/O_Serotypes-13-purple?style=for-the-badge)](#)
[![AMR_Families](https://img.shields.io/badge/AMR_Families-70-red?style=for-the-badge)](#)
[![Virulence_Families](https://img.shields.io/badge/Virulence_Families-44-red?style=for-the-badge)](#)
[![Plasmid_Replicons](https://img.shields.io/badge/Replicons-71-red?style=for-the-badge)](#)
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

We now have **59,404 public *Pseudomonas aeruginosa* genomes** indexed with metadata. The assemblies exist. The epidemiological metadata exists. The quality-control signals exist. And yet the most routine question in *P. aeruginosa* genomic epidemiology still requires a script.

Ask for *"all O11 isolates from clinical sources in the United States between 2015 and 2023 carrying a carbapenemase"* and watch what happens:

- You download metadata from one source.
- You download MLST results from another.
- You download serotyping results from a third.
- You download AMR, virulence, and plasmid-replicon calls from others.
- You write custom Python to reconcile accessions.
- You fix column names, version suffixes, missing metadata, and duplicate records.
- You iterate until the join does not silently drop genomes.
- **Then** you get your accession list.

That is not a data problem. That is an **interface problem**.

The data are public, but the workflow is fragmented. PSEUDA exists to remove that friction.

---

## 💡 The Solution: PSEUDA (https://argus-db.org/pseuda/)

**PSEUDA** compiles metadata, quality control, MLST, PAST O-serotyping, AMR genes, virulence genes, and plasmid replicons for public *Pseudomonas aeruginosa* genomes into a **single, queryable interface**.

The current build provides a complete metadata foundation for **59,404 genomes** with a **44,873-genome typing layer** (MLST + PAST) and gene layers for AMR, virulence, and plasmid replicons.

| Category | Modules |
|---|---|
| **Metadata** | Assembly accession · organism · source · host · country · collection year · BioProject · BioSample |
| **Quality control** | CheckM status · assembly level · RefSeq status |
| **Typing** | MLST (Pasteur) · PAST O-serotype · ST × O-serotype matrix · high-risk-clone flagging |
| **Genes** | AMR · Virulence · Plasmid replicons |
| **Epidemiology** | Country · isolation source · host · collection year · temporal trends |
| **Retrieval** | Search · filter · 5-mode group comparison · export accession lists · one-click NCBI links |

> **The core deliverable is accession retrieval.**

---

## 🆕 What's New in This Build (site v0.2.2)

<details open>
<summary><b>🔗 Clickable NCBI links on all seven retrieval pages</b></summary>

<br>

Every identifier in the MLST, PAST, MASTER, AMR, Virulence, Plasmids, and Geography tables is now a direct link to the matching NCBI page, opening in a new tab:

| Column | Destination |
|---|---|
| Assembly accession (GCA) | NCBI Datasets genome page |
| RefSeq (GCF) | NCBI Datasets genome page |
| BioSample | NCBI BioSample |
| BioProject | NCBI BioProject |
| WGS project | NCBI Nucleotide (nuccore) |

Retrieval is now a two-step flow: filter the table, then click straight through to the genome record or feed the exported accession list to `datasets download genome accession`.

</details>

<details open>
<summary><b>🌍 Geography v3.1: searchable filters, Show all / Reset, raw source column</b></summary>

<br>

- **Searchable filter dropdowns** — click any filter (continent, country, source, host, assembly level, platform) and type to narrow a scrollable option panel. Value caps are gone: every country, source, host, and platform is listed, sorted most-genomes-first.
- **Show all / Reset** buttons in the ⚙ Columns panel — show every QC and provenance column at once, or restore the default view. Column choices remain remembered between visits.
- **Source (raw)** — a new toggleable column showing the untouched NCBI isolation-source string alongside the normalized value.
- **Full NCBI link set** — Geography is the richest page yet: accessions, GCF, GCA, BioSample, BioProject, and WGS projects are all clickable.

</details>

<details open>
<summary><b>🔁 Incremental data mergers: batches are now deletable</b></summary>

<br>

`merge_genes.py` and `merge_plasmids.py` treat the existing merged TSVs as the source of truth for what is already typed:

- Already-typed accessions are skipped during batch parsing (no re-work, no double-counting).
- New accessions are merged into the old rows, and all outputs (including `plasmid_genome_summary.tsv`) are rewritten from the union.
- Previous outputs are backed up as `*.pre-merge.bak` before every overwrite.
- Re-running with no new batches reports exactly **0 new accessions**.

This means raw batch results can be deleted or archived after merging. `--rebuild` restores the old from-scratch behavior when needed.

</details>

<details>
<summary><b>🧫 Typing layer: 44,873 genomes (75.5% of the index)</b></summary>

<br>

| Metric | Value |
|---|---:|
| Genomes with MLST | **44,873** |
| MLST assigned | **43,175 (96.2%)** |
| Unique MLST sequence types | **2,857** |
| Genomes with PAST O-serotype | **44,873** |
| PAST assigned | **42,175 (94.0%)** |
| Unique PAST O-serotypes | **13** |
| Genomes with both ST and O assigned | **40,709 (90.7%)** |

The most common type is **ST235** (2,870 genomes · 6.6%) and the most common O-serotype is **O6** (10,346). The most frequent combined type is **ST235 · O11** (2,688 genomes). O6 + O11 together account for **47.2%** of assigned genomes.

</details>

<details>
<summary><b>🧬 Plasmid replicon module: 71 replicons across 2,915 genomes</b></summary>

<br>

A third gene layer joins AMR and virulence: plasmid replicon calls, stored in the same long-format, pivot-ready tables with their own explorer page.

</details>

<details>
<summary><b>🆕 Four interactive analysis pages</b></summary>

<br>

- **📈 Trends** — temporal timelines for the top STs, O-serotypes, and AMR families, built on Chart.js
- **⚖️ Compare** — side-by-side group profiles in **5 modes: ST · O-serotype · country · source · year**, with shared-axis bars
- **🧭 Lineages** — the **top-50 ST clones** with per-clone O-types, AMR, VF, and replicon breadth, and year ranges
- **🧬 Plasmids** — replicon explorer with the same search, filter, and export machinery as AMR and virulence

</details>

<details>
<summary><b>📦 Chunked-data architecture for 40K+-row tables</b></summary>

<br>

The MLST, PAST, MASTER, gene, and geography pages no longer inline their genomes. Each writes the HTML shell plus numbered JSON chunks (`*_genomes.NNN.json`) with a manifest, fetched progressively by the page. A 44,873-genome master table loads as fast as a 999-genome one used to.

</details>

<details>
<summary><b>🌍 World Antimicrobial Awareness Week 2026</b></summary>

<br>

The landing page carries a dedicated **WAAW 2026** section: **13,439 genomes with carbapenemases** and **7,164 genomes in high-risk clones** among the typed layer.

</details>

<details>
<summary><b>⌨️ PSEUDA CLI v0.1.0 — coming soon</b></summary>

<br>

A terminal interface for the same accession-first queries is in final preparation. The **CLI Manual** page is already live with signature queries and the full flag reference. **Next up after the CLI: SRA run accession IDs** joined into the metadata layer.

</details>

---

## 🌍 The Scale: Why This Matters

| Metric | Value |
|---|---:|
| **Metadata-indexed genomes** | **59,404** |
| **Genomes with MLST** | **44,873** |
| **Genomes with PAST O-serotype** | **44,873** |
| **MLST assigned** | **43,175 (96.2%)** |
| **PAST assigned** | **42,175 (94.0%)** |
| **Unique MLST sequence types** | **2,857** |
| **Unique PAST O-serotypes** | **13** |
| **Countries represented** | **118** |
| **Source categories** | **22** |
| **Collection-year range** | **1900–2026** |
| **CheckM-pass genomes** | **22,631 (38.1%)** |
| **Genomes with RefSeq equivalents** | **17,754 (29.9%)** |
| **Top MLST** | **ST235 (2,870 · 6.6%)** |
| **Top O-serotype** | **O6 (10,346)** |
| **Top MLST/O-serotype combination** | **ST235 · O11 (2,688)** |
| **O6 + O11 share of assigned** | **19,920 (47.2%)** |
| **Carbapenemase genomes** | **13,439** |
| **High-risk-clone genomes** | **7,164** |
| **AMR gene families indexed** | **70 (93 freq-table entries · 29,788 genomes)** |
| **Virulence gene families indexed** | **44 (52 freq-table entries · 29,795 genomes)** |
| **Plasmid replicons indexed** | **71 (2,915 genomes)** |

> **Two known one-offs, queued for reconciliation:** the landing-page index computes **2,858** unique STs (the typed-table pages compute 2,857), and the index counts **118 countries** while the geography page computes 117 (one country has no map centroid and is skipped from the map, not from the tables).

PSEUDA is not yet a fully typed resource. It is a **complete metadata backbone** with a **75.5% typed layer** and gene results for the annotated subset.

That distinction matters: absence of an MLST, O-serotype, AMR, virulence, or replicon result does **not** mean biological absence. It means the genome has not yet been processed.

---

## 👁️ Part of the ARGUS Family

PSEUDA is the **Pseudomonas aeruginosa** member of **ARGUS** (*Antimicrobial Resistance Genomic Unified Surveillance*), a family of independent, open genomic surveillance resources dedicated to WHO priority ESKAPE pathogens.

Named for **Argus Panoptes**, the hundred-eyed giant of Greek myth who never slept, ARGUS is built on a simple premise: antimicrobial-resistance surveillance must be **unified** to be useful.

**🏛️ ARGUS umbrella:** [**argus-db.org**](https://argus-db.org/)

| Resource | Pathogen | Status |
|---|---|---|
| 🦖 **SAURUS** | *Staphylococcus aureus* | ✅ live |
| 🌑 **ECLIPSE** | *Escherichia coli* | 🚧 in progress |
| 🌊 **ABYSS** | *Acinetobacter baumannii* | 🚧 in progress |
| 🏆 **KLEOS** | *Klebsiella pneumoniae* | 📋 planned |
| 💧 **PSEUDA** | *Pseudomonas aeruginosa* | 🚧 **typing expansion** |
| 👑 **EMPIRE** | *Enterococcus faecium* | 📋 planned |
| 🌀 **ENTROPY** | *Enterobacter* spp. | 📋 planned |

Every sibling shares the same architecture: a static site, accession-first design, and a shared generator template.

---

## 🎯 Project Goal: Annotate All Public *P. aeruginosa* Genomes

PSEUDA is being built incrementally toward a single milestone: **the complete typing and annotation of every public *Pseudomonas aeruginosa* genome** in the NCBI Assembly database.

| Milestone | Scope | Status |
|---|---|---|
| **v0.1** | 59,404 metadata-indexed genomes · first 999-genome typed batch · AMR and virulence integration · full static site | ✅ **done** |
| **v0.2** | Typing expansion to **44,873 genomes (75.5%)** · plasmid replicon module · Trends / Compare / Lineages / Plasmids pages · chunked-data architecture · clickable NCBI links on every page · searchable geography filters · incremental mergers | 🚧 **CURRENT** |
| **v0.3** | **PSEUDA CLI v0.1.0** · **SRA run accession IDs** in the metadata layer | 🔜 **next** |
| **v0.4** | Additional typing schemes · phage and mobile-element context · population-structure depth | 📋 planned |
| **v1.0** | Comprehensive coverage of public *P. aeruginosa* genomes · frozen versioned release | 🎯 target |

---

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🧫 Typing pages

- **MLST explorer** — live search, pills, filters
- **PAST O-serotype explorer**
- **Master typing page** — MLST + PAST + metadata + high-risk flag in one table
- **MLST × O-serotype matrix**
- **Continent, country, source, and decade filters**
- **Clickable NCBI links on every identifier**
- **Accession-list export**

</td>
<td width="50%" valign="top">

### 💊 Gene retrieval pages

- **AMR, virulence, and plasmid replicon explorers**
- **Curated headline gene panels**
- **Gene-frequency tables**
- **Gene × ST / O-serotype / geography joins**
- **Clickable accession links to NCBI Datasets**
- **Long-format, pivot-ready data**

</td>
</tr>
<tr>
<td valign="top">

### 📈 Trends & comparison

- **Temporal trends** for top STs, O-serotypes, and AMR families (Chart.js)
- **Compare page** — 5 modes: ST · O-serotype · country · source · year
- **Side-by-side profiles** with carbapenemase rates, exoU/exoS balance, top ST/O/family/gene/replicon/source/country
- **Shared-axis bar comparisons** across both groups
- **Lineages page** — top-50 ST clones with full layer breadth

</td>
<td valign="top">

### 🌍 Geography & metadata

- **118 countries**, **22 source categories**
- **1900–2026 collection timeline**
- **Interactive geographic map** with chunked genome loading
- **Searchable filter dropdowns** with no value caps
- **CheckM quality dashboard**
- **RefSeq coverage dashboard**

</td>
</tr>
<tr>
<td valign="top">

### 📥 Bulk downloads

- Every merged table as `.tsv.gz`
- **10 data files · 8.1 MB total · 1,454,081 rows**
- Complete bundled archive `pseudoscope_data_all.zip` (7.8 MB)
- Row counts and file sizes displayed on the downloads page

</td>
<td valign="top">

### 🛠️ Reproducible build

- **One-command full rebuild** — `python3 merged/build_all.py` (14 steps)
- **Determinism gate** — `python3 merged/build_all.py --check` runs everything twice and md5-compares all 15 pages
- **Incremental mergers** — type new genomes in batches, merge, then delete the batches
- Modular pure-Python generators, no framework
- Static HTML output, no database server required
- Deployable to GitHub Pages or any static host

</td>
</tr>
</table>

---

## 🚀 Quick Start

### 🌐 Run the site locally

```bash
git clone https://github.com/bbeckley-hub/pseuda.git
cd pseuda/docs
python3 -m http.server 8000
```

Open:

```text
http://localhost:8000/
```

> ⚠️ **HTTP required.** The chunked pages use `fetch()` to load JSON. Browsers block this from `file://` URLs. Served over HTTP, it just works. (Charts need `docs/assets/chart.min.js` — copy it from the SAURUS repo.)

---

### Example workflow: retrieve O11 genomes from clinical sources carrying carbapenemases

1. Open the **Compare** page, mode **O-serotype**, and profile **O11** — or go straight to retrieval:
2. Open the **PAST** page and filter `O-serotype = O11`.
3. Add `Source = clinical`.
4. Click any accession to inspect its NCBI record, or export the accession list.
5. Feed it to NCBI:

```bash
datasets download genome accession --inputfile accessions.txt
```

---

### Example workflow: identify ST235 · O11 genomes

1. Open the **MASTER** page.
2. Filter `MLST = ST235`.
3. Filter `O-serotype = O11`.
4. Inspect geography, source, host, collection year, and QC status — every accession, BioSample, and BioProject links straight to NCBI.
5. Export the accession list.

The current build contains **2,688 ST235 · O11 genomes**.

---

## 🧪 Build Pipeline

PSEUDA is generated by one reproducible, dependency-ordered pipeline:

```bash
cd merged
python3 build_all.py            # full 14-step build
python3 build_all.py --check    # build twice + md5-compare all 15 pages
```

The 14 steps, in order:

1. `build_compare_data.py` — comparison feed (`docs/data/compare_data.json`)
2. `generate_index.py` — landing page
3. `generate_mlst.py` — `pages/mlst.html`
4. `generate_past.py` — `pages/past.html`
5. `generate_master.py` — `pages/master.html`
6. `generate_gene_page.py` — `pages/amr.html`, `pages/vir.html`, `pages/plasmid.html`
7. `generate_trends.py` — `trends.html`
8. `generate_compare.py` — `compare.html`
9. `generate_geography.py` — `geography.html`
10. `generate_statistics.py` — `statistics.html`
11. `generate_lineages.py` — `lineages.html`
12. `generate_downloads.py` — `downloads.html` + compressed data bundle
13. `generate_manual.py` — `manual.html`
14. `generate_about.py` — `about.html`

`--check` is the release gate: **0 failed steps + all 15 pages SAME** = `ALL GOOD -- site is built and deterministic`. The full build completes in **under 2 minutes**.

---

## 📁 Repository Structure

```text
pseuda/
├── README.md
├── LICENSE
├── images/                        # banner and other repo assets
├── docs/                          # generated GitHub Pages site
│   ├── index.html                 # landing page
│   ├── trends.html                # temporal trends (Chart.js)
│   ├── compare.html               # 5-mode group comparison
│   ├── geography.html             # geography, source, host, year, QC
│   ├── statistics.html            # cross-tabulated statistics
│   ├── lineages.html              # top-50 ST clone explorer
│   ├── downloads.html             # bulk download index
│   ├── manual.html                # CLI manual (v0.1.0 coming soon)
│   ├── about.html                 # project background and resources
│   ├── assets/
│   │   └── chart.min.js           # Chart.js (from the SAURUS repo)
│   ├── data/
│   │   ├── metadata.tsv.gz
│   │   ├── accessions.txt.gz
│   │   ├── mlst_all.tsv.gz
│   │   ├── past_all.tsv.gz
│   │   ├── amr_all.tsv.gz
│   │   ├── amr_gene_freq.tsv.gz
│   │   ├── vir_all.tsv.gz
│   │   ├── vir_gene_freq.tsv.gz
│   │   ├── plasmid_all.tsv.gz
│   │   ├── plasmid_gene_freq.tsv.gz
│   │   ├── pseudoscope_data_all.zip
│   │   ├── compare_data.json
│   │   ├── geography.json
│   │   ├── geography_genomes.001-005.json
│   │   └── geography_manifest.json
│   └── pages/                     # chunked-data pages
│       ├── mlst.html
│       ├── past.html
│       ├── master.html
│       ├── amr.html
│       ├── vir.html
│       ├── plasmid.html
│       └── data/
│           ├── mlst.json / mlst_genomes.001-004.json / mlst_manifest.json
│           ├── past.json / past_genomes.001-004.json / past_manifest.json
│           ├── master.json / master_genomes.001-004.json / master_manifest.json
│           ├── amr_samples.001-003.json / amr_samples_manifest.json
│           ├── vir_samples.001-003.json / vir_samples_manifest.json
│           └── plasmid_samples.001.json / plasmid_samples_manifest.json
└── merged/                        # merge pipeline, generators, and runner
    ├── build_all.py               # ← one-command runner + --check determinism gate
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
    ├── merge_genes.py             # incremental AMR + virulence merger
    ├── merge_plasmids.py          # incremental plasmid merger
    └── *.tsv                      # merged, analysis-ready tables
```

> `merged/` contains the local pipeline and is not part of the public static site.

---

## 🛠️ Regenerating Pages

The recommended method is the runner:

```bash
cd merged
python3 build_all.py             # full rebuild, dependency order
python3 build_all.py --check     # determinism gate (release check)
```

### Manual regeneration

```bash
python3 merged/generate_index.py
python3 merged/generate_mlst.py
python3 merged/generate_past.py
python3 merged/generate_master.py
python3 merged/generate_gene_page.py          # builds amr + vir + plasmid
python3 merged/generate_trends.py
python3 merged/build_compare_data.py          # before generate_compare.py
python3 merged/generate_compare.py
python3 merged/generate_geography.py
python3 merged/generate_statistics.py
python3 merged/generate_lineages.py
python3 merged/generate_downloads.py
python3 merged/generate_manual.py
python3 merged/generate_about.py
```

### Adding new genomes (incremental workflow)

```bash
# 1. Type new genomes → results land in batches/batch_N/
# 2. Merge (only NEW accessions are added; existing rows are untouched)
python3 merged/merge_genes.py
python3 merged/merge_plasmids.py
# 3. Batch files can now be deleted or archived
# 4. Rebuild the site
python3 merged/build_all.py
```

---

## 🧬 Data Status

PSEUDA separates coverage into four explicit layers:

| Layer | Meaning |
|---|---|
| **Metadata-indexed** | Genome has a metadata record in the master index |
| **MLST-typed** | Genome has an MLST result |
| **PAST-typed** | Genome has a PAST O-serotype result |
| **Gene-annotated** | Genome has AMR, virulence, and/or replicon results |

A genome can be metadata-indexed but not yet typed. A genome can be typed but not yet gene-annotated. This distinction prevents absent results from being misread as negative biological findings.

---

## 📚 Citation

If you use PSEUDA, please cite the resource, the underlying metadata source, and the typing tools.

> **Beckley B.** PSEUDA: Pseudomonas aeruginosa Surveillance, Epidemiology & Unified Data Atlas — an interactive web resource for metadata, typing, and gene-based genome retrieval in *Pseudomonas aeruginosa*. 2026.

> **NCBI Assembly, BioSample, and RefSeq databases** provide genome, metadata, and assembly provenance.

> **MLST (Pasteur scheme) and PAST** provide sequence typing and O-serotype results for the typed genome layer.

---

## 🤝 Contributing

We welcome:

- 🐛 **Bug reports**
- 💡 **Feature suggestions**
- 🧬 **Data corrections**
- 📊 **New metadata sources**
- 🌍 **Geographic crosswalks and country-name normalization**
- 🧪 **New typing or gene-annotation modules**

Please keep pages **self-contained**, preserve the shared visual style, and ensure that every generated page can be rebuilt from the pipeline with `python3 merged/build_all.py --check` passing.

---

## 📄 License

**MIT License**: free to use, modify, and redistribute. Attribution appreciated.

See [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with 🧬 as part of ARGUS**

*Turning fragmented *Pseudomonas aeruginosa* genomic data into coherent surveillance.*

[**🏠 PSEUDA**](https://argus-db.org/pseuda/) ·
[**👁️ ARGUS**](https://argus-db.org/) ·
[**🦖 SAURUS**](https://saurus-db.org/)

**[⭐ Star this repo](https://github.com/bbeckley-hub/pseuda)** if you find it useful.

</div>
