# Catalog Reference

```{admonition} TL;DR
:class: tip
Every surface of the catalog explained: the seven table columns, the five facet groups with their live counts, the sort orders, the two layouts, the exports, the command palette, and the detail modal. Labels and defaults match the application's own inventories in `Site/Assets/Js/App.js`.
```

## 📋 The Table Columns

| Column | The content | Sortable | Hideable |
| --- | --- | --- | --- |
| **#** 🔢 | The dataset's position in the current sort order. | No | Yes |
| **Dataset** 🗂️ | The name with its emoji icon; clicking opens the detail modal, and the name is the anchor to the standalone page. | Yes (A→Z, Z→A) | No |
| **Anatomy** 🫀 | The organ or anatomical system, with a tooltip carrying the full form (hover or focus the abbreviation). | Yes | Yes |
| **Modality** 📡 | The imaging or data modality, with a tooltip carrying the full description. | Yes | Yes |
| **Tasks** 🎯 | One badge per supported task type. | No | Yes |
| **Classes** 🏷️ | The class-structure badge (Binary, Multiclass, Multi-label, Ordinal, Time-Series, Other); the tooltip carries the raw class text. | Yes | Yes |
| **Last Accessed** 📅 | The date the curators verified the dataset's source. | Yes (newest/oldest first) | Yes |
| **Source** 🔗 | The host badge linking the authoritative repository, plus the **Copy** (source link) and **Cite** (BibTeX) actions. | No | No |

## 🎛️ The Facet Groups

Facets combine with **AND across groups** and **OR within a group** — Segmentation + MRI shows every dataset that is both; MRI + CT shows datasets of either modality.

| The group | The values | The live counts |
| --- | --- | --- |
| **Tasks** 🎯 | 19 types — Multiclass Classification (41), Segmentation (34), Classification (25), Binary Classification (18), Localization (6), Ordinal Classification (5), Multi-label (3), Detection (3), and 11 more | The chip count is the value's share of all 107 datasets |
| **Modalities** 📡 | 22 values — Histopathology (26), X-ray (15), CT Scan (13), MRI (12), Endoscopy (8), Fundus (7), and 16 more | Same |
| **Anatomy and Organs** 🫀 | 27 values — Lungs (20), Breast (14), Brain (13), Gastrointestinal (9), and 23 more | Same |
| **Class Structure** 🏷️ | 6 values — Multiclass (55), Binary (38), Ordinal (8), Multi-label (3), Other (2), Time-Series (1) | Same |
| **Source Hosts** 🔗 | 20 values — kaggle.com (60), data.mendeley.com (9), doi.org (8), zenodo.org (6), github.com (4), and 15 more | Same |

## 🔍 The Search

The search field debounces at 150 ms and scans the dataset name, the title, the anatomy, the modality, the task types, the class structure, the source host, and the slug. Multi-term queries **narrow**: `brain tumor` shows only datasets matching both terms. Match highlighting marks every hit when the setting is on (Settings → Behavior → **Highlight search matches**).

## ↕️ The Sort Orders

| The order | What it does |
| --- | --- |
| 🔤 Name A→Z / Z→A | Alphabetical by the catalog name, with a locale-aware collator. |
| 📅 Recently / Oldest accessed | By the parsed access date. |
| 🫀 Anatomy / Modality A→Z | Alphabetical by the group's label. |

Sorting is also available by clicking a column header (and `Enter` on a focused header), and the active column reports its direction through `aria-sort`.

## 🖼️ The Layouts

| Layout | What it shows | When it fits |
| --- | --- | --- |
| **Table** 📋 | The dense comparison view with every column and the pager (25/50/100/All rows per page). | Comparing datasets side by side. |
| **Cards** 🃏 | A responsive grid — the icon, the name, the anatomy/modality/class chips, the task badges, the access date, and the source host. | Exploring on a phone or a narrow window. |

## ⬇️ The Exports

| The export | The format | What it carries |
| --- | --- | --- |
| **Export CSV** 📊 | UTF-8 CSV with a BOM, quoted fields, CRLF rows | The filtered datasets: name, anatomy, modality, tasks, class structure, class type, access date, source URL, source host, and the details-page URL. |
| **Export JSON** 🧾 | A JSON envelope with the release version and the export timestamp | The same records as structured objects. |
| **Export Markdown** 📝 | A GitHub-style table | The filtered shortlist, ready to paste into a README or an issue. |
| **Copy share link** 🔗 | The address bar's URL | The full filter state — opening it restores the exact view. |

## ⌘ The Command Palette

`Ctrl + K` opens the palette. It fuzzy-searches two groups — **Datasets** (the top seven name matches) and **Commands** (every catalog action: the view switches, the theme toggle, the exports, the share link, the documentation, the repository, the author, the support link) — and remembers the last six executed commands under a **Recent** group. The scoring rewards consecutive letters and exact prefixes, so `bra tum` finds the brain-tumor datasets the same way `brain tumor` does.

## 🪟 The Detail Modal

Clicking a dataset's name opens the modal: the study line, the full metadata table (anatomy, modality, tasks, class structure, totals, image size, data format, split, demographics, access date), and the BibTeX block with its copy actions. The footer links the standalone page and the authoritative source; the modal closes on `Esc`, on the backdrop click, and on the ✖ button — and returns the focus to the row that opened it.

## 📄 The Dataset Pages

Every dataset also has its standalone page (the modal's **Open the full page**, or the address `…/Datasets/<name>.html`): the breadcrumb, the study line, the metadata and composition tables, the usage notes and considerations, the suggested preprocessing pipeline, the associated resources, and the citation — with **Copy citation**, **Copy source link**, and **Print** actions, and the theme picker in the header.

```{mermaid}
flowchart TD
  Search["Search field"] --> Pipeline{"Query +<br/>facet filters"}
  Facets["The five facet groups"] --> Pipeline
  Pipeline --> Sort["The active sort"] --> Page["The page slice"]
  Page --> Table["Table view"]
  Page --> Cards["Card view"]
  Table --> Modal["The detail modal"]
  Cards --> Modal
  Modal --> Page2["The standalone dataset page"]
  Table --> Export["The exports: CSV / JSON / Markdown"]
```
