# Medical AI Datasets

```{admonition} TL;DR
:class: tip
A curated, metadata-only catalog of **479 medical imaging and clinical datasets** for AI research — each with its anatomy, modality, tasks, class structure, formats, provenance, and BibTeX citation. Use these pages to learn the catalog; use the [site](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/) to search it. This documentation covers the current catalog.
```

<!-- The badge suite — generated locally by scripts/MakeDocBadges.py from the catalog data and the catalog date, so every number is counted, never typed. -->
<div class="badge-row" role="img" aria-label="The catalog at a glance: 479 datasets, 33 modalities, 33 anatomies, 29 task types, 164 source hosts, 432 BibTeX citations, 479 dataset pages, catalog updated 2026-12-31, CC BY-NC 4.0, Sphinx plus Furo docs.">
  <img src="_static/badges/datasets.svg" alt="479 datasets" loading="lazy">
  <img src="_static/badges/modalities.svg" alt="33 modalities" loading="lazy">
  <img src="_static/badges/anatomies.svg" alt="33 anatomies" loading="lazy">
  <img src="_static/badges/task-types.svg" alt="29 task types" loading="lazy">
  <img src="_static/badges/source-hosts.svg" alt="164 source hosts" loading="lazy">
  <img src="_static/badges/citations.svg" alt="432 BibTeX citations" loading="lazy">
  <img src="_static/badges/dataset-pages.svg" alt="479 dataset pages" loading="lazy">
  <img src="_static/badges/updated.svg" alt="Catalog updated 2026-12-31" loading="lazy">
  <img src="_static/badges/license.svg" alt="CC BY-NC 4.0" loading="lazy">
  <img src="_static/badges/docs.svg" alt="Sphinx plus Furo documentation" loading="lazy">
</div>

**[Open the catalog](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)** · [GitHub repository](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence) · [Report a dataset error](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=DatasetReport.yml)

## 🗺️ The Documentation Map

| When you want to…                                                    | Read                                                                                                                      |
|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| 🔍 Find a dataset for your task in five minutes                      | {doc}`getting-started`                                                                                                    |
| 🧭 Understand every column, facet, and control of the catalog        | {doc}`catalog-reference`                                                                                                  |
| ⚙️ Look up a setting and its default                                 | {doc}`settings-reference`                                                                                                 |
| 🧬 Read or extend the dataset record schema                          | {doc}`data-model`                                                                                                         |
| ♿ Know exactly what the accessibility suite does and does not solve | {doc}`accessibility`                                                                                                      |
| 🤝 Contribute a dataset or run the local gates                       | [CONTRIBUTING.md](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/blob/main/CONTRIBUTING.md) |
| 🩺 Check a behavior that looks like a defect                         | [KNOWN-ISSUES.md](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/blob/main/KNOWN-ISSUES.md) |

## 📊 The Catalog at a Glance

Every number on this page is counted from the catalog data by `scripts/MakeCoverageFigure.py` — never hand-typed.

| Facet                       | Count |
|-----------------------------|-------|
| 🗂️ Datasets                 | 479   |
| 📡 Modalities               | 26    |
| 🫀 Anatomies and organs     | 33    |
| 🎯 Task types               | 29    |
| 🔗 Source hosts             | 67    |
| 📚 BibTeX citations carried | 432   |
| 📄 Standalone dataset pages | 479   |

```{figure} _static/coverage-chart.png
:alt: A three-panel coverage profile: the full 33-value modality distribution and the full 29-value task-type distribution as ranked horizontal bar charts colored on a teal-to-blue medical ramp, plus a class-structure donut with the 479-dataset total in its center.
:align: center
The catalog's coverage profile, rendered at print quality in the site's medical palette — every value counted live from `datasets.json` by `scripts/MakeCoverageFigure.py`, and nothing typed by hand: the leading modalities are histopathology (37), X-ray (20), CT (51), and MRI (43); the leading task types are Segmentation (167), Multiclass Classification (42), and Binary Classification (20); the class structure splits into Binary (122), Multiclass (106), and Ordinal (9).
```

```{figure} _static/anatomy-chart.png
:alt: A two-panel anatomy and source profile: the full 33-value anatomy and organ distribution and the top 16 source hosts as ranked horizontal bar charts on the same teal-to-blue medical ramp.
:align: center
The catalog's anatomy and source profile — the same counted-live discipline: the leading anatomies are Lungs (43), Brain (30), and Breast (19); the leading source hosts are kaggle.com (76), doi.org (33), and zenodo.org (27).
```

## 🧩 How the Pieces Fit

```{mermaid}
flowchart LR
  Sources["Dataset Sources/<br/>479 Markdown pages"] --> Extract["ExtractDatasetCatalog.py"]
  Legacy["The legacy catalog table<br/>(reconciliation only)"] --> Extract
  Extract --> Data["Site/Assets/Data/datasets.json"]
  Sources --> Pages["BuildDatasetPages.py"]
  Data --> Pages
  Pages --> Site["Site/Datasets/<br/>479 generated pages"]
  Data --> App["Site/index.html<br/>the catalog application"]
  Site --> Deploy["GitHub Pages"]
  App --> Deploy
  Deploy --> Sitemap["MakeSitemap.py<br/>sitemap.xml + robots.txt"]
```

The chain is one-directional on purpose: the Markdown sources are the content of record, every downstream surface is
generated, and CI rebuilds and diffs the generated files so a hand edit can never silently drift.

## 👤 The Author

**Hossam Magdy Balaha** — Ph.D. candidate and graduate teaching assistant in the Bioengineering Department at the
University of Louisville, and assistant lecturer in the Computer Engineering and Control Systems Department at Mansoura
University. Research covers medical image analysis, deep learning, and computer vision, with 50+ journal papers, a U.S.
patent, and best-student-paper recognition at ICPR 2024.

| The companion projects                   | The link                                                                                                    |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| 🏗️ Advanced Vision Architecture Pipeline | [GitHub](https://github.com/HossamBalaha/Advanced-Vision-Architecture-Classification-and-Analysis-Pipeline) |
| 🧰 HMB Helpers Package                   | [GitHub](https://github.com/HossamBalaha/HMB-Helpers-Package)                                               |
| 🌐 The author's portfolio and CV         | [hossambalaha.github.io](https://hossambalaha.github.io/)                                                   |

## ⚖️ Licensing and Citation

The repository's own content is
licensed [CC BY-NC 4.0](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/blob/main/LICENSE);
every dataset listed remains under its publisher's terms. When you use a dataset, cite its original source first — the
machine-readable entry for the catalog itself lives
in [CITATION.cff](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/blob/main/CITATION.cff).

## 📖 The Pages

```{toctree}
:maxdepth: 2
:caption: The guide

getting-started
catalog-reference
settings-reference
data-model
accessibility
```
