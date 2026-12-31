# Settings Reference

```{admonition} TL;DR
:class: tip
Every tab and every row of the settings dialog — 24 settings across six tabs, each with its control shape, its options, and its default. The inventory matches the `SettingsSchema` registry in `Site/Assets/Js/Shared.js`; the dialog stages changes until **Apply**, and the About tab exports, imports, and resets the whole set.
```

## 🪟 The Dialog

The settings dialog (the ⚙️ header button, or the palette's **Open settings** command) renders a vertical rail on the
left and the content on the right; the rail carries a flat **Search settings…** box that finds any row in any tab —
typing a query switches to the owning tab, scrolls to the row, and ring-highlights it, with a per-tab match badge.
Changes stay a **draft until Apply**; **Cancel** discards them, and the footer's "Unsaved changes" notice marks the
dirty state.

## 🎨 The Appearance Tab

| The setting         | The control                         | The options                                                                                                                                                                                                                                                       | The default          |
|---------------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| 🎨 Interface theme  | The theme swatch grid (18 swatches) | Clinical Light, Clinical Dark, Clinic Paper, Night Ward, Scrub Green, Radiology Dark, ICU Frost, Anesthesia, Telemetry Neon, Vitals Amber, Chart Paper, Ink Contrast, Hospital White, Clinic Mint, Breast Care Pink, Pediatric Ward, Oncology Ward, Emergency Bay | Clinical Light       |
| 🖥️ Follow system    | A button beside the swatches        | Follow the OS color scheme                                                                                                                                                                                                                                        | Off (Clinical Light) |
| 🔠 Text size        | A select                            | 90%, 100%, 110%, 125%, 130%                                                                                                                                                                                                                                       | 100%                 |
| 📏 Layout density   | A select                            | Comfortable, Compact                                                                                                                                                                                                                                              | Comfortable          |
| 😀 Show emoji icons | A switch                            | On / Off                                                                                                                                                                                                                                                          | On                   |

## ♿ The Accessibility Tab

The twelve switches of the accessibility suite — they stack freely, apply before the first paint on every page, and
persist per device. {doc}`accessibility` documents what each one does and the suite's honest limits.

| The setting                   | The control | The default                                                 |
|-------------------------------|-------------|-------------------------------------------------------------|
| ⬛ High contrast              | A switch    | Off                                                         |
| 🎯 Enhanced focus outline     | A switch    | Off                                                         |
| 🦋 Reduce motion              | A switch    | Off (the OS `prefers-reduced-motion` is honored regardless) |
| 🪟 Reduce transparency        | A switch    | Off                                                         |
| 🔗 Underline links            | A switch    | Off                                                         |
| 📖 Readable spacing           | A switch    | Off                                                         |
| 🔤 Dyslexia-friendly font     | A switch    | Off                                                         |
| 🎨 Mute colors                | A switch    | Off                                                         |
| 👁️ Color-blind safe palette   | A switch    | Off                                                         |
| 🖱️ Large click targets        | A switch    | Off                                                         |
| 🔢 Aligned numbers            | A switch    | Off                                                         |
| 🔊 Screen reader descriptions | A switch    | Off                                                         |

## 🗂️ The Table and Data Tab```{mermaid}

flowchart LR
Open["⚙️ Open Settings"] --> Change["🖱️ Change any control<br/>(a draft — nothing saved yet)"]
Change --> Apply["✅ Apply — the draft persists<br/>to this browser's localStorage"]
Change --> Discard["❌ Close — the draft is dropped"]
Apply --> Carry["📤 Export / Import / Reset<br/>from the About tab"]

```

## 🗂️ The Table and Data Tab

| The setting | The control | The options | The default |
| --- | --- | --- | --- |
| 🖼️ Default view | A select | Cards, Mini cards, Compact list, Grouped by organ, Grouped by task, Grouped by host, A–Z index, Table | Cards |
| 📄 Rows per page | A select | 15, 25, 50, 100, All | 15 |
| ↕️ Default sort | A select | Name A→Z, Name Z→A, Last accessed newest/oldest first, Anatomy A→Z, Modality A→Z | Name A→Z |
| 📌 Sticky table header | A switch | On / Off | On |

## ⚙️ The Behavior Tab

| The setting | The control | The options | The default |
| --- | --- | --- | --- |
| ✨ Highlight search matches | A switch | On / Off | On |
| 💾 Remember filters between visits | A switch | On / Off | On |
| ⚠️ Confirm before clearing filters | A switch | On / Off | Off |
| 🗗 Open dataset pages in a new tab | A switch | On / Off | On |

## ⌨️ The Shortcuts Tab

The static keyboard reference — the same table the `?` shortcut opens.

| Keys | The action |
| --- | --- |
| `Ctrl + K` | Open the command palette |
| `/` | Focus the search field |
| `Esc` | Close the topmost layer |
| Arrow keys | Move within menus, lists, and palette results |
| `Enter` | Open the focused row, item, or command |
| `?` | Open the shortcuts reference |
| `T` | Cycle between the light and dark themes |

## ℹ️ The About Tab

The project card (the live dataset and host counts, the license, the documentation link) and the settings-storage controls: **Export** downloads the preferences as JSON, **Import** loads a previously exported file (merging only known keys), and **Reset** restores every default. The "Stored locally" indicator states the storage model: the preferences persist in this browser's `localStorage` only — nothing is sent anywhere.

## 🗃️ What Lives Where

| The concern | The store |
| --- | --- |
| The settings (theme, accessibility, data, behavior) | `localStorage["MedicalDatasetsSettings"]` |
| The visible-column choices | `localStorage["MedicalDatasetsColumns"]` |
| The palette's recent commands | `localStorage["MedicalDatasetsPaletteRecents"]` |
| The theme applied before the first paint | `Theme.js` reads the settings key and applies it in the head, so a returning visitor never sees a flash of the wrong theme |
