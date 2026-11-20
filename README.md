<div align="center">

<img src="images/pseuda_banner.png" alt="PSEUDA banner" width="100%">

# 💧 PSEUDA

**Pseudomonas aeruginosa Unified Resource for Universal Surveillance**

*One database. Every typing module. Every genome geolocated. Every interface, web and terminal.*

[![Live Site](https://img.shields.io/badge/🌐_Live_Site-d4af37?style=for-the-badge)](https://bbeckley-hub.github.io/pseuda/)
[![Release](https://img.shields.io/badge/Release-v0.1.0-2ea043?style=for-the-badge)](#)
[![Genomes](https://img.shields.io/badge/Genomes-59,404-blue?style=for-the-badge)](#)
[![Typed Genomes](https://img.shields.io/badge/Typed_Genomes-999-orange?style=for-the-badge)](#)
[![MLST Types](https://img.shields.io/badge/MLST_Types-290-purple?style=for-the-badge)](#)
[![O_Serotypes](https://img.shields.io/badge/O_Serotypes-11-purple?style=for-the-badge)](#)
[![Countries](https://img.shields.io/badge/Countries-118-0ea5e9?style=for-the-badge)](#)
[![Part of ARGUS](https://img.shields.io/badge/Part%20of-ARGUS-0a1628?style=for-the-badge)](https://argus-db.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[**🏠 Home**](https://bbeckley-hub.github.io/pseuda/) ·
[**🧫 MLST**](https://bbeckley-hub.github.io/pseuda/) ·
[**🧫 PAST**](https://bbeckley-hub.github.io/pseuda/) ·
[**🧬 Master**](https://bbeckley-hub.github.io/pseuda/) ·
[**💊 AMR**](https://bbeckley-hub.github.io/pseuda/) ·
[**🦠 Virulence**](https://bbeckley-hub.github.io/pseuda/) ·
[**🌍 Geography**](https://bbeckley-hub.github.io/pseuda/) ·
[**📊 Statistics**](https://bbeckley-hub.github.io/pseuda/) ·
[**📥 Downloads**](https://bbeckley-hub.github.io/pseuda/) ·
[**ℹ️ About**](https://bbeckley-hub.github.io/pseuda/)

</div>

---

## 🚨 The Problem: *P. aeruginosa* Genomic Data Is Public, but Retrieval Is Still Manual

We now have **59,404 public *Pseudomonas aeruginosa* genomes** indexed with metadata. The assemblies exist. The epidemiological metadata exists. The quality-control signals exist. And yet the most routine question in *P. aeruginosa* genomic epidemiology still requires a script.

Ask for *“all O11 isolates from clinical sources in the United States between 2015 and 2023 carrying an AMR determinant”* and watch what happens:

- You download metadata from one source.
- You download MLST results from another.
- You download serotyping results from a third.
- You download AMR and virulence gene calls from another.
- You write custom Python to reconcile accessions.
- You fix column names, version suffixes, missing metadata, and duplicate records.
- You iterate until the join does not silently drop genomes.
- **Then** you get your accession list.

That is not a data problem. That is an **interface problem**.

The data are public, but the workflow is fragmented. PSEUDA exists to remove that friction.

---

## 💡 The Solution: PSEUDA (https://bbeckley-hub.github.io/pseuda/)

**PSEUDA** compiles metadata, quality control, MLST, O-serotyping, AMR genes, and virulence genes for public *Pseudomonas aeruginosa* genomes into a **single, queryable interface**.

The initial release provides a complete metadata foundation for **59,404 genomes**, with the first **999 genomes** processed through MLST and PAST O-serotyping.

| Category | Modules |
|---|---|
| **Metadata** | Assembly accession · organism · source · host · country · collection year · BioProject · BioSample |
| **Quality control** | CheckM status · assembly level · RefSeq status |
| **Typing** | MLST · PAST O-serotype |
| **Genes** | AMR · Virulence |
| **Epidemiology** | Country · isolation source · host · collection year |
| **Retrieval** | Search · filter · export accession lists |

> **The core deliverable is accession retrieval.**

---

## 🆕 What’s New in v0.1.0

**Release date:** 2026-11-20

PSEUDA’s first public build establishes the complete resource architecture and releases the first typed genome batch.

<details open>
<summary><b>🧬 Full metadata index: 59,404 public *P. aeruginosa* genomes</b></summary>

<br>

PSEUDA now indexes **59,404** public *P. aeruginosa* genomes with metadata covering:

- Country of origin
- Isolation source
- Host species
- Collection year
- Assembly level
- RefSeq status
- CheckM quality status
- BioProject and BioSample identifiers

The metadata index spans **118 countries**, **22 source categories**, **151 host categories**, and collection years from **1900 to 2026**.

</details>

<details open>
<summary><b>🧫 First typing batch: 999 genomes with MLST and PAST</b></summary>

<br>

The first processed batch includes **999 genomes** with both MLST and PAST O-serotype results.

| Metric | Value |
|---|---:|
| Genomes with MLST | **999** |
| MLST assignment rate | **100.0%** |
| Unique MLST sequence types | **290** |
| Genomes with PAST O-serotype | **999** |
| PAST assignment rate | **95.7%** |
| Unique PAST O-serotypes | **11** |
| Genomes with both MLST and PAST | **956** |

The most common current types are **ST235** and **O11**. The most frequent combined type is **ST235 · O11**, represented by 58 genomes.

</details>

<details>
<summary><b>💊 Initial AMR and virulence gene integration</b></summary>

<br>

The first annotated genomes contribute:

- **16 AMR gene families**
- **40 virulence gene families**
- **93 AMR gene entries** in the frequency table
- **52 virulence gene entries** in the frequency table

AMR and virulence results are stored in long-format tables, with one row per genome–gene-family observation. This format is designed for filtering, pivoting, and direct export into downstream analyses.

</details>

<details>
<summary><b>🌍 Geography, QC, and statistics dashboards</b></summary>

<br>

PSEUDA includes interactive pages for:

- Geographic distribution
- Isolation source
- Host species
- Collection timeline
- CheckM quality status
- RefSeq coverage
- MLST × O-serotype cross-tabulation
- MLST × source cross-tabulation
- MLST × decade cross-tabulation
- O-serotype × source cross-tabulation
- O-serotype × decade cross-tabulation

</details>

<details>
<summary><b>📥 Bulk downloads and reproducible data release</b></summary>

<br>

Every merged table is available as a compressed TSV, with a complete bundled archive:

| File | Contents |
|---|---|
| `metadata.tsv.gz` | Full metadata index for 59,404 genomes |
| `accessions.txt.gz` | All indexed genome accessions |
| `mlst_all.tsv.gz` | MLST results for typed genomes |
| `past_all.tsv.gz` | PAST O-serotype results for typed genomes |
| `amr_all.tsv.gz` | AMR gene hits by genome and gene family |
| `amr_gene_freq.tsv.gz` | AMR gene-family frequencies |
| `vir_all.tsv.gz` | Virulence gene hits by genome and gene family |
| `vir_gene_freq.tsv.gz` | Virulence gene-family frequencies |
| `pseudoscope_data_all.zip` | Complete bundled release |

The current release contains **121,050 rows** across eight downloadable data tables.

</details>

---

## 🌍 The Scale: Why This Matters

| Metric | Value |
|---|---:|
| **Metadata-indexed genomes** | **59,404** |
| **Genomes with MLST** | **999** |
| **Genomes with PAST O-serotype** | **999** |
| **Genomes with both MLST and PAST** | **956** |
| **Unique MLST sequence types** | **290** |
| **Unique PAST O-serotypes** | **11** |
| **Countries represented** | **118** |
| **Source categories** | **22** |
| **Host categories** | **151** |
| **Collection-year range** | **1900–2026** |
| **CheckM-pass genomes** | **22,631** |
| **Genomes with RefSeq equivalents** | **17,754** |
| **Top MLST** | **ST235** |
| **Top O-serotype** | **O11** |
| **Top MLST/O-serotype combination** | **ST235 · O11** |
| **AMR gene families indexed** | **16** |
| **Virulence gene families indexed** | **40** |

PSEUDA is not yet a fully typed resource. It is an **initial release with a complete metadata backbone** and the first batch of typing and gene results.

That distinction matters: absence of an MLST, O-serotype, AMR, or virulence result does **not** mean biological absence. It means the genome has not yet been processed.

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
| 💧 **PSEUDA** | *Pseudomonas aeruginosa* | 🚧 **initial release** |
| 👑 **EMPIRE** | *Enterococcus faecium* | 📋 planned |
| 🌀 **ENTROPY** | *Enterobacter* spp. | 📋 planned |

Every sibling shares the same architecture: a static site, accession-first design, and a shared generator template.

---

## 🎯 Project Goal: Annotate All Public *P. aeruginosa* Genomes

PSEUDA is being built incrementally toward a single milestone: **the complete typing and annotation of every public *Pseudomonas aeruginosa* genome** in the NCBI Assembly database.

| Milestone | Scope | Status |
|---|---|---|
| **v0.1** | 59,404 metadata-indexed genomes · first 999 genomes typed with MLST and PAST · AMR and virulence integration · full static site | ✅ **CURRENT** |
| **v0.2** | Expand MLST and PAST to additional genome batches | 📋 next |
| **v0.3** | Expand AMR and virulence gene annotation | 📋 next |
| **v0.4** | Add additional typing and genomic modules | 📋 planned |
| **v0.5** | Cross-module filtering and advanced query interface | 📋 planned |
| **v1.0** | Comprehensive coverage of public *P. aeruginosa* genomes · frozen versioned release | 🎯 target |

---

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🧫 Typing pages

- **MLST explorer** with live search and filtering
- **PAST O-serotype explorer**
- **Master typing page** combining MLST, PAST, metadata, and high-risk-genome status
- **MLST × O-serotype matrix**
- **Country, source, host, and decade filters**
- **Sortable and filterable tables**
- **Accession-list export**

</td>
<td width="50%" valign="top">

### 💊 Gene retrieval pages

- **AMR gene explorer**
- **Virulence gene explorer**
- **Curated headline gene panels**
- **Gene-frequency tables**
- **Source-level gene-hit tables**
- **Accession-list export**
- **Long-format, pivot-ready data**

</td>
</tr>
<tr>
<td valign="top">

### 🌍 Geography & metadata

- **118 countries**
- **22 source categories**
- **151 host categories**
- **1900–2026 collection timeline**
- **Interactive geographic map**
- **CheckM quality dashboard**
- **RefSeq coverage dashboard**

</td>
<td valign="top">

### 📊 Statistics

- MLST × O-serotype cross-tabulation
- MLST × source cross-tabulation
- MLST × decade cross-tabulation
- O-serotype × source cross-tabulation
- O-serotype × decade cross-tabulation
- Top ST and O-serotype rankings

</td>
</tr>
<tr>
<td valign="top">

### 📥 Bulk downloads

- Every merged table as `.tsv.gz`
- Full metadata index
- Accession-only export
- Long-format gene tables
- Complete bundled ZIP archive
- Row counts and file sizes displayed on the downloads page

</td>
<td valign="top">

### 🛠️ Reproducible build

- One-command full rebuild
- Modular Python generators
- Deterministic merge pipeline
- Static HTML output
- No database server required
- Deployable to GitHub Pages or any static host

</td>
</tr>
</table>

---

## 🚀 Quick Start

### 🌐 Run the site locally

```bash
git clone [https://github.com/bbeckley-hub/pseuda.git](https://github.com/bbeckley-hub/pseuda.git)
cd pseuda/docs
python3 -m http.server 8000
```

Open:

```text
http://localhost:8000/
```

> ⚠️ **HTTP required.** The gene retrieval pages use `fetch()` to load JSON. Browsers block this from `file://` URLs. Served over HTTP, it just works.

---

### Example workflow: retrieve O11 genomes from clinical sources

1. Open the **PAST** page.
2. Filter `O-serotype = O11`.
3. Add `Source = clinical`.
4. Export the accession list.
5. Feed it to NCBI:

```bash
datasets download genome accession --inputfile accessions.txt
```

---

### Example workflow: identify ST235 · O11 genomes

1. Open the **Master** page.
2. Filter `MLST = ST235`.
3. Filter `O-serotype = O11`.
4. Inspect geography, source, host, collection year, and QC status.
5. Export the accession list.

The current release contains **58 ST235 · O11 genomes**.

---

## 🧪 Build Pipeline

PSEUDA is generated by a single reproducible pipeline:

```bash
python scripts/run_all.py
```

The pipeline:

1. Merges MLST and PAST batch results.
2. Merges AMR and virulence gene results.
3. Generates the MLST, PAST, master, AMR, and virulence pages.
4. Generates the geography and QC dashboard.
5. Generates statistics, about, landing, and downloads pages.
6. Compresses downloadable tables and bundles the complete data release.

The current full build completes in **under 10 seconds**.

---

## 📁 Repository Structure

```text
pseuda/
├── README.md
├── LICENSE
├── batches/                       # Raw and intermediate batch-analysis outputs
├── docs/                          # Generated GitHub Pages site
│   ├── index.html                 # Landing page
│   ├── about.html                 # Project background and resources
│   ├── geography.html             # Geography, source, host, year, and QC
│   ├── statistics.html            # Cross-tabulated statistics
│   ├── downloads.html             # Bulk download index
│   ├── data/
│   │   ├── metadata.tsv.gz
│   │   ├── accessions.txt.gz
│   │   ├── mlst_all.tsv.gz
│   │   ├── past_all.tsv.gz
│   │   ├── amr_all.tsv.gz
│   │   ├── amr_gene_freq.tsv.gz
│   │   ├── vir_all.tsv.gz
│   │   ├── vir_gene_freq.tsv.gz
│   │   └── pseudoscope_data_all.zip
│   └── pages/
│       ├── master.html
│       ├── mlst.html
│       ├── past.html
│       ├── amr.html
│       └── vir.html
├── extras/                        # Supporting resources
├── merged/                        # Merged, analysis-ready TSV tables
└── scripts/                       # Build, merge, and site-generation scripts
```

> `batches/`, `merged/`, and `scripts/` contain the local pipeline and are not part of the public static site.

---

## 🛠️ Regenerating Pages

The recommended method is:

```bash
python scripts/run_all.py
```

### Manual regeneration

```bash
python scripts/merge_pseudoscope.py
python scripts/merge_genes.py

python scripts/generate_mlst.py
python scripts/generate_past.py
python scripts/generate_master.py
python scripts/generate_gene_page.py
python scripts/generate_geography.py
python scripts/generate_statistics.py
python scripts/generate_about.py
python scripts/generate_index.py
python scripts/generate_downloads.py
```

---

## 🧬 Data Status

PSEUDA separates coverage into four explicit layers:

| Layer | Meaning |
|---|---|
| **Metadata-indexed** | Genome has a metadata record in the master index |
| **MLST-typed** | Genome has an MLST result |
| **PAST-typed** | Genome has a PAST O-serotype result |
| **Gene-annotated** | Genome has AMR and/or virulence gene results |

A genome can be metadata-indexed but not yet typed. A genome can be typed but not yet gene-annotated. This distinction prevents absent results from being misread as negative biological findings.

---

## 🗺️ Roadmap

<details open>
<summary><b>v0.1: Foundation and first typed batch</b> ✅ CURRENT</summary>

<br>

- [x] Metadata index for **59,404** genomes
- [x] MLST results for **999** genomes
- [x] PAST O-serotype results for **999** genomes
- [x] AMR gene integration
- [x] Virulence gene integration
- [x] Master typing page
- [x] Geography and QC dashboard
- [x] Statistics page
- [x] Bulk downloads
- [x] Complete static-site architecture
- [x] One-command reproducible build

**Version stamp:** `v0.1.0 · 59,404 GENOMES · 999 TYPED · 2026-11-20`

</details>

<details>
<summary><b>v0.2: Expand typing</b> 📋 next</summary>

<br>

- [ ] Process additional MLST and PAST batches
- [ ] Increase typed-genome coverage
- [ ] Improve unresolved or unknown typing calls
- [ ] Add typing-quality and confidence indicators
- [ ] Expand cross-tabulation views

</details>

<details>
<summary><b>v0.3: Expand gene annotation</b> 📋 planned</summary>

<br>

- [ ] Process additional AMR and virulence batches
- [ ] Normalize gene-family naming across sources
- [ ] Expand curated headline gene panels
- [ ] Add gene-level filtering and export
- [ ] Add resistance-class and virulence-category views

</details>

<details>
<summary><b>v0.4: Additional modules</b> 📋 planned</summary>

<br>

- [ ] Additional *P. aeruginosa* typing schemes
- [ ] Plasmid replicon module
- [] Phage and mobile-element context
- [ ] Population-structure and lineage context
- [ ] Additional clinical and epidemiological metadata

</details>

<details>
<summary><b>v1.0: Full resource</b> 🎯 target</summary>

<br>

- [ ] Comprehensive coverage of public *P. aeruginosa* genomes
- [ ] Frozen, versioned data release
- [ ] Zenodo DOI
- [ ] Database manuscript
- [ ] Complete reproducibility package

</details>

---

## 📚 Citation

If you use PSEUDA, please cite the resource, the underlying metadata source, and the typing tools.

> **Beckley B.** PSEUDA: an interactive web resource for metadata, typing, and gene-based genome retrieval in *Pseudomonas aeruginosa*. 2026.

> **NCBI Assembly, BioSample, and RefSeq databases** provide genome, metadata, and assembly provenance.

> **MLST and PAST** provide sequence typing and O-serotype results for the initial typed genome batch.

---

## 🤝 Contributing

We welcome:

- 🐛 **Bug reports**
- 💡 **Feature suggestions**
- 🧬 **Data corrections**
- 📊 **New metadata sources**
- 🌍 **Geographic crosswalks and country-name normalization**
- 🧪 **New typing or gene-annotation modules**

Please keep pages **self-contained**, preserve the shared visual style, and ensure that every generated page can be rebuilt from the pipeline.

---

## 📄 License

**MIT License**: free to use, modify, and redistribute. Attribution appreciated.

See [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with 🧬 as part of ARGUS**

*Turning fragmented *Pseudomonas aeruginosa* genomic data into coherent surveillance.*

[**🏠 PSEUDA**](https://bbeckley-hub.github.io/pseuda/) ·
[**👁️ ARGUS**](https://argus-db.org/) ·
[**🦖 SAURUS**](https://saurus-db.org/)

**[⭐ Star this repo](https://github.com/bbeckley-hub/pseuda)** if you find it useful.

</div>
