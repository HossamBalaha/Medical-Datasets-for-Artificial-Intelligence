# Medical AI Datasets

A curated, metadata-only catalog of **107 medical imaging and clinical datasets** for artificial intelligence research. Every entry carries its anatomy, modality, supported tasks, class structure, data format, sizes, provenance, and a ready-to-copy BibTeX citation — with a direct link to the dataset's authoritative source. The repository hosts no raw data; it is a research index that links to the publishers.

<div align="center">

[![License](https://img.shields.io/badge/License-CC_BY--NC_4.0-4CAF50?style=flat-square)](LICENSE)
[![Site](https://img.shields.io/badge/Site-GitHub_Pages-667eea?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Docs](https://img.shields.io/badge/Docs-ReadTheDocs-8E44AD?style=flat-square)](https://medical-datasets-for-artificial-intelligence.readthedocs.io/)
[![Datasets](https://img.shields.io/badge/Datasets-107-03A9F4?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Modalities](https://img.shields.io/badge/Modalities-22-5E35B1?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Source Hosts](https://img.shields.io/badge/Source_Hosts-20-00897B?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Sponsor](https://img.shields.io/badge/Sponsor-Buy_Me_A_Coffee-FF5C5C?style=flat-square)](https://www.buymeacoffee.com/hossammbalaha)

</div>

## 🌐 The Catalog

The catalog lives at **[HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)** — a fully static web application that works offline once visited and carries exactly one third-party script — the owner's Google tag (GTM-TGT3ZSX2) for visit analytics.

| Surface | What it gives you |
| --- | --- |
| Faceted search | A debounced, multi-term search across names, anatomies, modalities, tasks, and source hosts, with match highlighting. |
| Five facet groups | Tasks (19 types), modalities (22), anatomies and organs (27), class structures (6 kinds), and source hosts (20) — combined with AND across groups and OR within a group. |
| Two layouts | A sortable, paginated table with toggleable columns and a responsive card grid. |
| Dataset pages | 107 standalone pages, one per dataset, carrying the metadata tables, usage notes, preprocessing pipeline, and the citation block. |
| Command palette | `Ctrl+K` opens a fuzzy-searchable palette over every dataset and every catalog action. |
| Settings dialog | 24 settings across appearance, accessibility, data, and behavior — with a flat search that jumps to the right tab and ring-highlights the row. |
| 12 interface themes | Light, dark, Solarized, Monokai, GitHub Dark, Nord, Dracula, Cyberpunk, Retro Arcade, and two high-contrast themes, plus an explicit "Follow system" option. |
| 12 accessibility switches | Text scaling (90–130%), high contrast, enhanced focus rings, reduce motion, reduce transparency, underline links, readable spacing, a hyperlegible font stack, muted colors, a color-blind-safe palette, 44px click targets, and tabular number alignment. |
| Exports | The filtered catalog as CSV, JSON, or Markdown, plus a shareable URL that carries the full filter state. |
| Citations | One-click BibTeX copy for the 100 datasets whose publishers provide one. |
| Offline support | A version-stamped service worker caches the shell and the catalog data for offline use. |

## 📊 The Coverage

The 107 datasets span the medical imaging and clinical data landscape. The counts below are recomputed from the catalog data by `scripts/ExtractDatasetCatalog.py` — they are counted, never hand-typed.

| Facet | Count | The leading values |
| --- | --- | --- |
| Datasets | 107 | — |
| Task types | 19 | Multiclass classification (41), segmentation (34), binary classification (18), localization (6), ordinal classification (5) |
| Modalities | 22 | Histopathology (26), X-ray (15), CT (13), MRI (12), endoscopy (8), fundus (7) |
| Anatomies and organs | 27 | Lungs (20), breast (14), brain (13), gastrointestinal (9), colorectal (6), retina (6), skin (6) |
| Class structures | 6 kinds | Multiclass (55), binary (38), ordinal (8), multi-label (3), time-series (1), other (2) |
| Source hosts | 20 | Kaggle (60), Mendeley Data (9), DOI registries (8), Zenodo (6), GitHub (4) |
| BibTeX citations | 100 | Ready to copy from the catalog and the dataset pages |

## 🗂️ Repository Layout

| Path | What it holds |
| --- | --- |
| `Site/` | The GitHub Pages web root: the catalog application, the 107 generated dataset pages, the assets, the PWA kit, `robots.txt`, and `sitemap.xml`. |
| `Dataset Sources/` | The 107 Markdown sources of the dataset pages — the content a contributor edits; the HTML pages are generated from these, never hand-edited. |
| `docs/` | The ReadTheDocs documentation source (Sphinx + MyST + Furo): the user guide, the catalog reference, the settings reference, and the data model page. |
| `scripts/` | The generation and validation suite: the catalog extractor, the page builder, the brand-asset generator, the sitemap generator, and the four check tools. |
| `.github/` | The workflows (Pages deploy, CI, release, stale tracker, CodeQL), the funding and issue-intake configuration, the CODEOWNERS routing, and the security posture file. |

## 🛠️ How the Repository Builds

Every generated surface is derived from its source by a script, and CI verifies the derived copies are fresh — a hand-edited generated file fails the build.

| Script | Produces | Runs |
| --- | --- | --- |
| `scripts/ExtractDatasetCatalog.py` | `Site/Assets/Data/datasets.json` — the catalog's single data file, reconciled against the legacy table. | On every source change |
| `scripts/BuildDatasetPages.py` | `Site/Datasets/*.html` — the 107 standalone pages from the Markdown sources. | On every source change |
| `scripts/MakeBrandAssets.py` | The logo, the favicon suite, the OG card, and the support QR — every icon size from one `logo.svg`. | On brand changes |
| `scripts/MakeSitemap.py` | `Site/sitemap.xml` and `Site/robots.txt` from the real file tree. | On every site change |

The one-command check suite runs every gate CI runs:

```bash
python scripts/RunAllChecks.py --with-docs
```

## 🤖 Repository Maintenance

| Workflow | What it does |
| --- | --- |
| `CI` | Governance check, regeneration freshness (the data and pages rebuilt and diffed), the site gate, and the documentation build with warnings as errors. |
| `Publish the site to GitHub Pages` | Validates the site bundle, stamps the service-worker cache with the commit sha, and deploys `Site/` through the official Pages actions. |
| `Release` | On a `v*` tag: verifies the tag matches `CITATION.cff`, builds a deterministic archive with its SHA-256 checksum, and publishes the GitHub release. |
| `Stale` | The 60/14 tracker policy — issues close after silence, pull requests are only marked, never auto-closed. |
| `CodeQL` | Static security analysis of the Python and JavaScript surfaces, weekly and on every pull request. |
| Dependabot | Weekly review lanes for the Actions pins and the documentation toolchain. |

The full maintenance story — the local gates, the tagging protocol, and the one-time Pages setup — lives in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## 🚀 Featured Projects

Companion research tools from the same author — promoted from the portfolio at [hossambalaha.github.io](https://hossambalaha.github.io/).

| Project | What it does |
| --- | --- |
| [Advanced Vision Architecture Pipeline](https://github.com/HossamBalaha/Advanced-Vision-Architecture-Classification-and-Analysis-Pipeline) | A production-grade PyTorch pipeline covering 30+ vision architectures (ViTs, CNNs, KANs, hybrids) with an explainable-AI suite. |
| [Praxam](https://github.com/HossamBalaha/Praxam) | A browser and desktop polyglot IDE for Python and 29+ languages, with streaming execution and figure capture. |
| [HMB Helpers Package](https://github.com/HossamBalaha/HMB-Helpers-Package) | Tested Python utility modules for computer vision, deep learning, and text analytics research. |
| [AnatoLab](https://github.com/HossamBalaha/AnatoLab) | An anatomy and physiology study environment with real-body 3D, live labs, and a classroom. |
| [HViT Medical](https://github.com/HossamBalaha/HViT-Medical) | The code for the HViT medical imaging paper — hierarchical vision transformers with explainability. |
| [HMBD v1](https://github.com/HossamBalaha/HMBD-v1) | An Arabic historical handwritten text dataset for recognition research. |

## 🤝 How to Contribute or Request a Dataset

- ➕ **Add a dataset**: submit a pull request adding one Markdown source under `Dataset Sources/` following the structure outlined in [`CONTRIBUTING.md`](CONTRIBUTING.md), then run the generation scripts.
- 🧪 **Report a metadata error**: open a [dataset report](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=DatasetReport.yml) — the intake form asks for the authoritative correction.
- 🐛 **Report a site issue**: open a [site issue](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=SiteIssue.yml) with reproduction steps.

## 📚 Documentation

The full guide — getting started, the catalog reference, every settings row, and the data model — is hosted on ReadTheDocs: **[medical-datasets-for-artificial-intelligence.readthedocs.io](https://medical-datasets-for-artificial-intelligence.readthedocs.io/)**.

## ⚖️ License and Ethical Use

- 📜 The repository's own content (the metadata catalog, the site, the scripts, the documentation) is licensed under [CC BY-NC 4.0](LICENSE); see [`IP_NOTICE.md`](IP_NOTICE.md) for what the license covers and what stays reserved.
- 🛡️ Every dataset listed remains subject to the license and terms of use of its original publisher; users are responsible for compliance with ethical guidelines, institutional review board requirements, and data usage agreements applicable to their research.
- 🔗 This repository does not host raw data files; it provides curated metadata and direct links to authoritative sources. See [`DISCLAIMER.md`](DISCLAIMER.md) for the liability and data-privacy terms.

## 📚 Citation

If you use this repository or any of its listed datasets in your research, please cite both:

1. 🔗 The original dataset source — every dataset page carries its BibTeX block.
2. 📦 This repository — GitHub's "Cite this repository" dialog renders the machine-readable entry in [`CITATION.cff`](CITATION.cff).

## ☕ Support the Project

The catalog is maintained as free, open research metadata. If it saved you time, you can support the author's work through [Buy Me A Coffee](https://www.buymeacoffee.com/hossammbalaha) — every coffee funds more curated datasets and tools.

## 📬 Contact

This repository is prepared by **Hossam Magdy Balaha** — Ph.D. candidate and graduate teaching assistant in the Bioengineering Department at the University of Louisville, and assistant lecturer at Mansoura University. For questions or inquiries, use the contact information on the author's CV at [hossambalaha.github.io](https://hossambalaha.github.io/).
