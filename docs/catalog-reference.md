# Catalog Reference

```{admonition} TL;DR
:class: tip
Every surface of the catalog explained: the seven table columns, the five facet groups with their live counts, the sort orders, the two layouts, the exports, the command palette, and the detail modal. Labels and defaults match the application's own inventories in `Site/Assets/Js/App.js`.
```

## 📋 The Table Columns

| Column               | The content                                                                                                                       | Sortable                  | Hideable |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------|----------|
| **#** 🔢             | The dataset's position in the current sort order.                                                                                 | No                        | Yes      |
| **Dataset** 🗂️       | The name with its emoji icon; clicking opens the detail modal, and the name is the anchor to the standalone page.                 | Yes (A→Z, Z→A)            | No       |
| **Anatomy** 🫀       | The organ or anatomical system, with a tooltip carrying the full form (hover or focus the abbreviation).                          | Yes                       | Yes      |
| **Modality** 📡      | The imaging or data modality, with a tooltip carrying the full description.                                                       | Yes                       | Yes      |
| **Tasks** 🎯         | One badge per supported task type.                                                                                                | No                        | Yes      |
| **Classes** 🏷️       | The class-structure badge (Binary, Multiclass, Multi-label, Ordinal, Time-Series, Other); the tooltip carries the raw class text. | Yes                       | Yes      |
| **Last Accessed** 📅 | The date the curators verified the dataset's source.                                                                              | Yes (newest/oldest first) | Yes      |
| **Source** 🔗        | The host badge linking the authoritative repository, plus the **Copy** (source link) and **Cite** (BibTeX) actions.               | No                        | No       |

## 🎛️ The Facet Groups

Facets combine with **AND across groups** and **OR within a group** — Segmentation + MRI shows every dataset that is
both; MRI + CT shows datasets of either modality.

How a raw source phrase becomes the facet chip you click — the canonicalizer folds synonyms (for example, both "Semantic
Segmentation" and "Segmentation" unify into `Segmentation`), and the raw text always stays on the record:

```{mermaid}
flowchart LR
  Raw["📝 The raw source text<br/>'🎭 Semantic Segmentation'"] --> Clean["🧹 The canonicalizer"]
  Clean --> Facet["🎯 The facet value<br/>Segmentation"]
  Facet --> Chip["🎛️ The facet chip<br/>with its live count"]
  Facet --> Card["🃏 The card's task line"]
  Facet --> Column["📋 The table's Task Types column"]
```

| The group                 | The values                                                                                                                                              | The live counts                                         |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| **Tasks** 🎯              | 29 types — Segmentation (268), Multiclass Classification (96), Classification (58), Binary Classification (52), Question Answering (16), Detection (14) | The chip count is the value's share of all 481 datasets |
| **Modalities** 📡         | 33 values — CT Scan (83), Histopathology (71), MRI (70), Fundus (43), Endoscopy (41), X-ray (32), and 27 more                                           | Same                                                    | Same | Same | Same | Same | Same | Same | Same | Same |
| **Anatomy and Organs** 🫀 | 33 values — Lungs (65), Brain (54), Gastrointestinal (38), Cells (35), and 29 more                                                                      | Same                                                    | Same | Same | Same | Same | Same | Same | Same | Same |
| **Class Structure** 🏷️    | 6 values — Multiclass (211), Binary (188), Other (50), Ordinal (21), Multi-label (8), Time-Series (1)                                                   | Same                                                    | Same | Same | Same | Same | Same | Same | Same | Same |
| **Source Hosts** 🔗       | 164 values — kaggle.com (96), github.com (63), doi.org (33), zenodo.org (28), cancerimagingarchive.net (15), and 159 more                               | Same                                                    | Same | Same | Same | Same | Same | Same | Same | Same |

## 🔍 The Search

The search field debounces at 150 ms and scans the dataset name, the title, the anatomy, the modality, the task types,
the class structure, the source host, and the slug. Multi-term queries **narrow**: `brain tumor` shows only datasets
matching both terms. Match highlighting marks every hit when the setting is on (Settings → Behavior → **Highlight search
matches**).

## ↕️ The Sort Orders

| The order                     | What it does                                                    |
|-------------------------------|-----------------------------------------------------------------|
| 🔤 Name A→Z / Z→A             | Alphabetical by the catalog name, with a locale-aware collator. |
| 📅 Recently / Oldest accessed | By the parsed access date.                                      |
| 🫀 Anatomy / Modality A→Z     | Alphabetical by the group's label.                              |

Sorting is also available by clicking a column header (and `Enter` on a focused header), and the active column reports
its direction through `aria-sort`.

## 🖼️ The Layouts

| Layout                     | What it shows                                                                                                                                                                                 | When it fits                                               |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| **Cards** 🃏 (the default) | A responsive grid — the icon, the name, the anatomy/modality/class chips, the task badges, the access date, the source host, and the "No longer available" badge when a source page is gone.  | Exploring on a phone or a narrow window.                   |
| **Mini cards** 🖼️          | The same cards, smaller and denser — the grid reflows to narrower columns so more datasets sit in one glance.                                                                                 | Scanning many datasets at once on a wide screen.           |
| **Grouped by organ** 🫀    | The page's cards grouped under their anatomy's heading (🫀 Cardiovascular, 🧠 Nervous System, …), each group with its dataset count.                                                          | Surveying a field organ by organ.                          |
| **Grouped by task** 🎯     | The page's cards grouped under their primary task's heading (✂️ Segmentation, 🔍 Classification, …).                                                                                          | Comparing datasets built for the same kind of work.        |
| **Grouped by host** 🏢     | The page's cards grouped under their source host's heading (zenodo.org, github.com, kaggle.com, …), the largest hosts first.                                                                  | Seeing where the data actually lives before downloading.   |
| **A–Z index** 🔤           | The compact rows grouped under first-letter headings (A, B, C, …) — the catalog as a book index.                                                                                              | Looking a dataset up by name.                              |
| **Compact list** 🧾        | One dense row per dataset — the name, the anatomy and modality, the leading tasks, the source host, and the availability flag — all on a single line (wrapping gracefully on narrow screens). | Working through the catalog quickly, one dataset per line. |
| **Table** 📋               | The dense comparison view with every column and the pager (15/25/50/100/All rows per page).                                                                                                   | Comparing datasets side by side.                           |

The **Cards** and **Table** quick buttons stay side by side in the toolbar; the **Mini cards**, **Compact list**,
**Grouped by organ**, **Grouped by task**, **Grouped by host**, and **A–Z index** layouts live in the ➕ more-views menu
beside them — the app's own themed popover, so it follows every clinic theme. Every layout is shareable through the URL
(`view=cards`, `view=mini`, `view=compact`, `view=organ`, `view=task`, `view=host`, `view=az`, `view=table`), settable
as the default in Settings → Table and Data, and served by the same result pager — the pagination bar rides under
whichever layout is active. The **Visible columns** control belongs to the table view alone and hides everywhere else.

## ⬇️ The Exports

| The export             | The format                                     | What it carries                                                                                                                                     |
|------------------------|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Export CSV** 📊      | UTF-8 CSV with a BOM, quoted fields, CRLF rows | The filtered datasets: name, anatomy, modality, tasks, class structure, class type, access date, source URL, source host, and the details-page URL. |
| **Export JSON** 🧾     | A JSON envelope with the export timestamp      | The same records as structured objects.                                                                                                             |
| **Export Markdown** 📝 | A GitHub-style table                           | The filtered shortlist, ready to paste into a README or an issue.                                                                                   |
| **Copy share link** 🔗 | The address bar's URL                          | The full filter state — opening it restores the exact view.                                                                                         |

## ⌘ The Command Palette

`Ctrl + K` opens the palette. It fuzzy-searches two groups — **Datasets** (the top seven name matches) and **Commands**
(every catalog action: the view switches, the theme toggle, the exports, the share link, the documentation, the
repository, the author, the support link) — and remembers the last six executed commands under a **Recent** group. The
scoring rewards consecutive letters and exact prefixes, so `bra tum` finds the brain-tumor datasets the same way
`brain tumor` does.

## 🪟 The Detail Modal

Clicking a dataset's name opens the modal: the study line, the availability banner when the record carries one, the full
metadata table (anatomy, modality, tasks, class structure, totals, image size, data format, split, demographics, access
date, availability), and the BibTeX block with its copy actions. The footer links the standalone page and the
authoritative source; the modal closes on `Esc`, on the backdrop click, and on the ✖ button — and returns the focus to
the row that opened it.

## 📄 The Dataset Pages

Every dataset also has its standalone page (the modal's **Open the full page**, or the address
`…/Datasets/<name>.html`): the breadcrumb, the study line, the metadata and composition tables, the usage notes and
considerations, the suggested preprocessing pipeline, the associated resources, and the citation — with **Copy
citation**, **Copy source link**, and **Print** actions, and the theme picker in the header.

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
