# Getting Started

```{admonition} TL;DR
:class: tip
Open the [catalog](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/), type what you are looking for, click facet chips to narrow, open a dataset's page, and copy its citation. This page walks the same path in five minutes and answers what to open for which goal.
```

## ⏱️ The First Five Minutes

| Minute | What to do                                                                                                                                                                | Where                                                                                                  |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| 1️⃣      | Open the catalog and read the stats strip — the live counts and the modality distribution tell you what the catalog covers.                                               | [The catalog](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)            |
| 2️⃣      | Type your organ or modality in the search field — `histopathology`, `brain`, `kaggle` — the results and the highlight update as you type.                                 | The toolbar's search field                                                                             |
| 3️⃣      | Click two or three facet chips — for example **Segmentation** under Tasks and **MRI** under Modalities — chips combine with AND across groups.                            | The facet panel                                                                                        |
| 4️⃣      | Click a dataset's name to open its detail modal; **Open the full page** loads the standalone page with the metadata tables, usage notes, and preprocessing pipeline.      | The card (the default layout) or the table row — the 🃏/📋 toggle in the toolbar switches between them |
| 5️⃣      | Copy what you need: the **Cite** button copies the BibTeX, the **Copy** button the source link, and the **Export ▾** menu the filtered catalog as CSV, JSON, or Markdown. | The row actions and the toolbar                                                                        |

The same journey as a diagram — every step happens in the browser, with nothing sent anywhere:

```{mermaid}
flowchart LR
  Open["📂 Open the catalog"] --> Search["🔍 Type a term<br/>(debounced at 150 ms)"]
  Search --> Facets["🎛️ Click facet chips<br/>(AND across groups, OR within one)"]
  Facets --> Inspect{"🃏 Card grid or<br/>📋 table?"}
  Inspect --> Modal["🪟 The detail modal"]
  Modal --> Page["📄 Open the full page<br/>metadata · notes · pipeline"]
  Page --> Export["⬇️ Export CSV / JSON / Markdown<br/>or copy the BibTeX"]
```

## 🖥️ The Three Surfaces

| Surface              | The address                                                                                           | What it is for                                                                                               |
|----------------------|-------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| 🗂️ The catalog       | [The GitHub Pages site](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/) | Search, filter, compare, and export datasets.                                                                |
| 📄 The dataset pages | `…/Datasets/<name>.html` (linked from every row)                                                      | The full record for one dataset: metadata, composition, usage notes, considerations, pipeline, and citation. |
| 📖 This guide        | The page you are reading                                                                              | How everything works, verified against the code.                                                             |

## 🎯 What to Open for Which Goal

| Your goal                                                 | The path                                                                                                                                                                                      |
|-----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🫁 "Which segmentation datasets of the lungs exist?"      | Search `lungs` → click the **Segmentation** task chip → read the rows; the Classes column separates binary from multiclass.                                                                   |
| 🧪 "I need a dataset with a train/test split I can cite." | Open the dataset pages and read the **Train/Test Split** row of the metadata table — the modal's quick view carries it too.                                                                   |
| 📋 "I want a shortlist for my lab meeting."               | Filter to your task and modality → **Export ▾ → Export CSV** → share the file; or **Copy share link** — the URL carries the full filter state.                                                |
| ✈️ "I work offline / on a plane."                         | Open the catalog once while online — the service worker caches the shell and the data; the export files work anywhere.                                                                        |
| ♿ "I cannot read this text comfortably."                 | Open **Settings → Accessibility** (the ⚙️ button) — the text scale, the dyslexia-friendly font, and high contrast are all there; {doc}`accessibility` explains the full suite.                |
| 🚑 "A dataset's link is dead / a value is wrong."         | Open a [dataset report](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=DatasetReport.yml) — the form asks for the authoritative correction. |

## ⌨️ The Keyboard Path

| Keys                 | What they do                                                                 |
|----------------------|------------------------------------------------------------------------------|
| `Ctrl + K` (`⌘ + K`) | Open the command palette — fuzzy search over every dataset and every action. |
| `/`                  | Focus the search field.                                                      |
| `T`                  | Switch between the light and dark themes.                                    |
| `?`                  | Open the shortcuts reference.                                                |
| `Esc`                | Close the topmost layer — the palette, a dialog, or a menu.                  |

## 🩺 Troubleshooting

| Symptom                                                             | The cause                                                                                    | The fix                                                                                                                                                                                        |
|---------------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🦴 The catalog shows the skeleton forever                           | The data file could not be fetched (an offline first visit, or a network block)              | The page offers a **Retry** button; check the connection and reload.                                                                                                                           |
| 📏 The table looks cramped / too dense                              | The density setting                                                                          | Open Settings → Appearance → **Layout density** → Comfortable; also check the text size row on the same tab.                                                                                   |
| 🔢 A facet chip count does not change when other filters are active | The chips show each value's catalog share, not the post-filter count (a documented decision) | Read the "N of 481 datasets" counter for the live result count; see [KNOWN-ISSUES.md](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/blob/main/KNOWN-ISSUES.md). |
| 📴 The offline catalog misses a dataset page                        | Pages cache on first visit; an unvisited page is not offline-available                       | Open the pages you need while online, or export the catalog as CSV/JSON.                                                                                                                       |
| 🔗 An old bookmark 404s                                             | The site moved from the Jekyll addresses to the generated pages                              | The 404 page's **Back to the catalog** link recovers in one click; the search finds the dataset by name.                                                                                       |
| 🔄 Everything looks wrong after a deploy                            | The browser served the previous release's cached shell                                       | A reload fetches the new service worker; the next reload serves the fresh cache (the deploy stamps the cache name with the commit).                                                            |
