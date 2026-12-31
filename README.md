# Medical AI Datasets

a curated, metadata-only catalog of **479 medical imaging and clinical datasets** for artificial intelligence research.
Every entry carries its anatomy, modality, supported tasks, class structure, data format, sizes, provenance, and a
ready-to-copy BibTeX citation — with a direct link to the dataset's authoritative source. The repository hosts no raw
data; it is a research index that links to the publishers.

<div align="center">

[![License](https://img.shields.io/badge/License-CC_BY--NC_4.0-4CAF50?style=flat-square)](LICENSE)
[![Site](https://img.shields.io/badge/Site-GitHub_Pages-667eea?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Buy Me A Coffee](https://img.shields.io/badge/Buy_Me_A_Coffee-say_thanks-FFDD00?style=flat-square&logo=buy-me-a-coffee&logoColor=black)](https://www.buymeacoffee.com/hossammbalaha)
[![Docs](https://img.shields.io/badge/Docs-ReadTheDocs-8E44AD?style=flat-square)](https://medical-datasets-for-artificial-intelligence.readthedocs.io/)
[![Datasets](https://img.shields.io/badge/Datasets-479-03A9F4?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Modalities](https://img.shields.io/badge/Modalities-26-5E35B1?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Source Hosts](https://img.shields.io/badge/Source_Hosts-67-00897B?style=flat-square)](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)
[![Sponsor](https://img.shields.io/badge/Sponsor-Buy_Me_A_Coffee-FF5C5C?style=flat-square)](https://www.buymeacoffee.com/hossammbalaha)

</div>

## 🌐 The Catalog

The catalog lives at
**[HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)** —
a fully static web application that works offline once visited and carries exactly one third-party script — the owner's
Google tag (GTM-TGT3ZSX2) for visit analytics.

| Surface                   | What it gives you                                                                                                                                                                                                                                                                                                                              |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Faceted search            | A debounced, multi-term search across names, anatomies, modalities, tasks, and source hosts, with match highlighting.                                                                                                                                                                                                                          |
| Five facet groups         | Tasks (19 types), modalities (22), anatomies and organs (33), class structures (6 kinds), and source hosts (20) — combined with AND across groups and OR within a group.                                                                                                                                                                       |
| Two layouts               | A responsive card grid (the default) and a sortable, paginated table with toggleable columns — one toggle apart.                                                                                                                                                                                                                               |
| Dataset pages             | 479 standalone pages, one per dataset, carrying the metadata tables, usage notes, preprocessing pipeline, and the citation block.                                                                                                                                                                                                              |
| Command palette           | `Ctrl+K` opens a fuzzy-searchable palette over every dataset and every catalog action.                                                                                                                                                                                                                                                         |
| Settings dialog           | 24 settings across appearance, accessibility, data, and behavior — with a flat search that jumps to the right tab and ring-highlights the row.                                                                                                                                                                                                 |
| 18 interface themes       | Clinical Light and Dark, Clinic Paper, Night Ward, Scrub Green, Radiology Dark, ICU Frost, Anesthesia, Telemetry Neon, Vitals Amber, Chart Paper, and Ink Contrast, plus six medical-clinic themes — Hospital White, Clinic Mint, Breast Care Pink, Pediatric Ward, Oncology Ward, and Emergency Bay — and an explicit "Follow system" option. |
| 12 accessibility switches | Text scaling (90–130%), high contrast, enhanced focus rings, reduce motion, reduce transparency, underline links, readable spacing, a hyperlegible font stack, muted colors, a color-blind-safe palette, 44px click targets, and tabular number alignment.                                                                                     |
| Exports                   | The filtered catalog as CSV, JSON, or Markdown, plus a shareable URL that carries the full filter state.                                                                                                                                                                                                                                       |
| Citations                 | One-click BibTeX copy for the 432 datasets whose publishers provide one.                                                                                                                                                                                                                                                                       |
| Availability flags        | Entries whose source page no longer resolves (verified manually) carry a "No longer available" badge in the table and the cards, a notice banner in the detail modal, and a warning banner on the dataset page — the entry stays for reference and provenance.                                                                                 |
| Offline support           | A version-stamped service worker caches the shell and the catalog data for offline use.                                                                                                                                                                                                                                                        |

## 📊 The Coverage

The 479 datasets span the medical imaging and clinical data landscape. The counts below are recomputed from the catalog
data by `scripts/ExtractDatasetCatalog.py` — they are counted, never hand-typed.

| Facet                | Count   | The leading values                                                                                                           |
|----------------------|---------|------------------------------------------------------------------------------------------------------------------------------|
| Datasets             | 479     | —                                                                                                                            |
| Task types           | 29      | Segmentation (268), Multiclass Classification (96), Classification (58), Binary Classification (52), Question Answering (16) |
| Modalities           | 33      | CT Scan (83), Histopathology (71), MRI (70), Fundus (43), Endoscopy (41)                                                     |
| Anatomies and organs | 33      | Lungs (65), Brain (54), Gastrointestinal (38), Cells (35), Eye (33)                                                          |
| Class structures     | 6 kinds | Multiclass (211), Binary (188), Other (50), Ordinal (21), Multi-label (8)                                                    |
| Source hosts         | 164     | kaggle.com (96), github.com (63), doi.org (33), zenodo.org (28), cancerimagingarchive.net (15)                               |
| BibTeX citations     | 432     | Ready to copy from the catalog and the dataset pages                                                                         |

## 🗂️ Repository Layout

| Path               | What it holds                                                                                                                                                        |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Site/`            | The GitHub Pages web root: the catalog application, the 479 generated dataset pages, the assets, the PWA kit, `robots.txt`, and `sitemap.xml`.                       |
| `Dataset Sources/` | The 479 Markdown sources of the dataset pages — the content a contributor edits; the HTML pages are generated from these, never hand-edited.                         |
| `docs/`            | The ReadTheDocs documentation source (Sphinx + MyST + Furo): the user guide, the catalog reference, the settings reference, and the data model page.                 |
| `scripts/`         | The generation and validation suite: the catalog extractor, the page builder, the brand-asset generator, the sitemap generator, and the four check tools.            |
| `.github/`         | The workflows (Pages deploy, CI, release, stale tracker, CodeQL), the funding and issue-intake configuration, the CODEOWNERS routing, and the security posture file. |

## 🛠️ How the Repository Builds

Every generated surface is derived from its source by a script, and CI verifies the derived copies are fresh — a
hand-edited generated file fails the build.

| Script                             | Produces                                                                                                | Runs                   |
|------------------------------------|---------------------------------------------------------------------------------------------------------|------------------------|
| `scripts/ExtractDatasetCatalog.py` | `Site/Assets/Data/datasets.json` — the catalog's single data file, reconciled against the legacy table. | On every source change |
| `scripts/BuildDatasetPages.py`     | `Site/Datasets/*.html` — the 479 standalone pages from the Markdown sources.                            | On every source change |
| `scripts/MakeBrandAssets.py`       | The logo, the favicon suite, the OG card, and the support QR — every icon size from one `logo.svg`.     | On brand changes       |
| `scripts/MakeSitemap.py`           | `Site/sitemap.xml` and `Site/robots.txt` from the real file tree.                                       | On every site change   |

The one-command check suite runs every gate CI runs:

```bash
python scripts/RunAllChecks.py --with-docs
```

## 🤖 Repository Maintenance

| Workflow                           | What it does                                                                                                                                           |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| `CI`                               | Governance check, regeneration freshness (the data and pages rebuilt and diffed), the site gate, and the documentation build with warnings as errors.  |
| `Publish the site to GitHub Pages` | Validates the site bundle, stamps the service-worker cache with the commit sha, and deploys `Site/` through the official Pages actions.                |
| `Release`                          | On a `v*` tag: runs the site gate, builds the deterministic archive with its SHA-256 checksum under its stable name, and publishes the GitHub release. |
| `Stale`                            | The 60/14 tracker policy — issues close after silence, pull requests are only marked, never auto-closed.                                               |
| `CodeQL`                           | Static security analysis of the Python and JavaScript surfaces, weekly and on every pull request.                                                      |
| Dependabot                         | Weekly review lanes for the Actions pins and the documentation toolchain.                                                                              |

The full maintenance story — the local gates, the tagging protocol, and the one-time Pages setup — lives in [
`CONTRIBUTING.md`](CONTRIBUTING.md).

## 🚀 Featured Projects

Companion research tools from the same author — promoted from the portfolio
at [hossambalaha.github.io](https://hossambalaha.github.io/).

| Project                                                                                                                                    | What it does                                                                                                                    |
|--------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| [Advanced Vision Architecture Pipeline](https://github.com/HossamBalaha/Advanced-Vision-Architecture-Classification-and-Analysis-Pipeline) | A production-grade PyTorch pipeline covering 30+ vision architectures (ViTs, CNNs, KANs, hybrids) with an explainable-AI suite. |
| [HMB Helpers Package](https://github.com/HossamBalaha/HMB-Helpers-Package)                                                                 | Tested Python utility modules for computer vision, deep learning, and text analytics research.                                  |
| [AnatoLab](https://github.com/HossamBalaha/AnatoLab)                                                                                       | An anatomy and physiology study environment with real-body 3D, live labs, and a classroom.                                      |
| [HViT Medical](https://github.com/HossamBalaha/HViT-Medical)                                                                               | The code for the HViT medical imaging paper — hierarchical vision transformers with explainability.                             |
| [HMBD v1](https://github.com/HossamBalaha/HMBD-v1)                                                                                         | An Arabic historical handwritten text dataset for recognition research.                                                         |

## 🤝 How to Contribute or Request a Dataset

- ➕ **Add a dataset**: submit a pull request adding one Markdown source under `Dataset Sources/` following the structure
  outlined in [`CONTRIBUTING.md`](CONTRIBUTING.md), then run the generation scripts.
- 🧪 **Report a metadata error**: open
  a [dataset report](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=DatasetReport.yml) —
  the intake form asks for the authoritative correction.
- 🐛 **Report a site issue**: open
  a [site issue](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=SiteIssue.yml)
  with reproduction steps.

## 📚 Documentation

The full guide — getting started, the catalog reference, every settings row, and the data model — is hosted on
ReadTheDocs:
**[medical-datasets-for-artificial-intelligence.readthedocs.io](https://medical-datasets-for-artificial-intelligence.readthedocs.io/)**.

## ⚖️ License and Ethical Use

- 📜 The repository's own content (the metadata catalog, the site, the scripts, the documentation) is licensed
  under [CC BY-NC 4.0](LICENSE); see [`IP_NOTICE.md`](IP_NOTICE.md) for what the license covers and what stays reserved.
- 🛡️ Every dataset listed remains subject to the license and terms of use of its original publisher; users are
  responsible for compliance with ethical guidelines, institutional review board requirements, and data usage agreements
  applicable to their research.
- 🔗 This repository does not host raw data files; it provides curated metadata and direct links to authoritative
  sources. See [`DISCLAIMER.md`](DISCLAIMER.md) for the liability and data-privacy terms.

## 📚 Citation

If you use this repository or any of its listed datasets in your research, please cite both:

1. 🔗 The original dataset source — every dataset page carries its BibTeX block.
2. 📦 This repository — GitHub's "Cite this repository" dialog renders the machine-readable entry in [
   `CITATION.cff`](CITATION.cff).

## ☕ Support the Project

The catalog is maintained as free, open research metadata — it is free and stays free. If it saved you time, you can say
thanks through [Buy Me A Coffee](https://www.buymeacoffee.com/hossammbalaha); every coffee funds more curated datasets
and tools. The site footer carries the same support item with a phone-scannable QR (click it to enlarge).

<div align="center">
  <a href="https://www.buymeacoffee.com/hossammbalaha" title="Support the project — an optional coffee on Buy Me A Coffee">
    <img src="Site/Assets/support/qr-code.png" alt="The support QR — scan it with a phone camera to open the Buy Me A Coffee page" width="140" height="140"/>
  </a>
</div>

## 📬 Contact

This repository is prepared by **Hossam Magdy Balaha** — Ph.D. candidate and graduate teaching assistant in the
Bioengineering Department at the University of Louisville, and assistant lecturer at Mansoura University. For questions,
corrections, licensing discussions, and collaboration proposals, use any channel below.

|                       |                                                                                                   |
|-----------------------|---------------------------------------------------------------------------------------------------|
| 🌐 **Website / CV**   | [hossambalaha.github.io](https://hossambalaha.github.io/)                                         |
| 📧 **Email**          | [h3ossam@gmail.com](mailto:h3ossam@gmail.com)                                                     |
| 🐙 **GitHub**         | [github.com/HossamBalaha](https://github.com/HossamBalaha)                                        |
| 🎓 **Google Scholar** | [scholar.google.com/…/S_EDE0QAAAAJ](https://scholar.google.com/citations?user=S_EDE0QAAAAJ&hl=en) |
| 🆔 **ORCID**          | [orcid.org/0000-0002-0686-4411](https://orcid.org/0000-0002-0686-4411)                            |
| 🧪 **ResearchGate**   | [researchgate.net/profile/Hossam_Balaha2](https://www.researchgate.net/profile/Hossam_Balaha2)    |
| 💼 **LinkedIn**       | [linkedin.com/in/hossam-magdy-balaha](https://www.linkedin.com/in/hossam-magdy-balaha)            |

Degrees, appointments, publications, and citation metrics change over time — the up-to-date CV is always
at [hossambalaha.github.io](https://hossambalaha.github.io/).
