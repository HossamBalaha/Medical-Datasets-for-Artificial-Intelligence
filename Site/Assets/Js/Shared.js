/* ============================================================================
   Medical AI Datasets — Shared.js
   The single registry both surfaces load: the site metadata, the theme
   registry, the settings schema and engine, the shared utilities, and the
   chrome wiring (the theme quick menu and the back-to-top affordance) the
   catalog page and every generated dataset page share.
   ========================================================================== */

"use strict";

/* ============================================================================
   1. The constants and the metadata registry
   ========================================================================== */

// The site metadata: the version comes from the single version source stamped at build time.
const SiteMeta = {
  "RepositoryUrl": "https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence",
  "IssuesUrl": "https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues",
  "DocsUrl": "https://medical-datasets-for-artificial-intelligence.readthedocs.io/",
  "AuthorName": "Hossam Magdy Balaha",
  "AuthorUrl": "https://hossambalaha.github.io/",
  "AuthorEmail": "h3ossam@gmail.com",
  "FundingUrl": "https://www.buymeacoffee.com/hossammbalaha",
  "LicenseName": "CC BY-NC 4.0",
  "LicenseUrl": "https://creativecommons.org/licenses/by-nc/4.0/"
};

// The theme registry: one entry per CSS variable block — the picker, the quick
// menu, and the settings rows all read THIS list, so a theme joins everywhere at once.
const ThemeRegistry = [
  {
    "Id": "modern-light",
    "Name": "Clinical Light",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #0d9488 0%, #2563eb 100%)"
  },
  {
    "Id": "modern-dark",
    "Name": "Clinical Dark",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #0d222c 0%, #2dd4bf 100%)"
  },
  {
    "Id": "solarized-light",
    "Name": "Clinic Paper",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #faf6ec 0%, #0f766e 100%)"
  },
  {
    "Id": "solarized-dark",
    "Name": "Night Ward",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #031a21 0%, #22d3ee 100%)"
  },
  {
    "Id": "monokai",
    "Name": "Scrub Green",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #0b2b21 0%, #10b981 100%)"
  },
  {
    "Id": "github-dark",
    "Name": "Radiology Dark",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #0a141e 0%, #38bdf8 100%)"
  },
  {"Id": "nord", "Name": "ICU Frost", "Kind": "dark", "Swatch": "linear-gradient(135deg, #2e3440 0%, #8fbcbb 100%)"},
  {
    "Id": "dracula",
    "Name": "Anesthesia",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #161328 0%, #a5b4fc 100%)"
  },
  {
    "Id": "cyberpunk",
    "Name": "Telemetry Neon",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #020817 0%, #22d3ee 100%)"
  },
  {
    "Id": "retro-arcade",
    "Name": "Vitals Amber",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #171106 0%, #f59e0b 100%)"
  },
  {
    "Id": "high-contrast-light",
    "Name": "Chart Paper",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #ffffff 0%, #0000cc 100%)"
  },
  {
    "Id": "high-contrast-dark",
    "Name": "Ink Contrast",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #000000 0%, #8ab4ff 100%)"
  },
  {
    "Id": "hospital-white",
    "Name": "Hospital White",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #ffffff 0%, #0f766e 100%)"
  },
  {
    "Id": "clinic-mint",
    "Name": "Clinic Mint",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #e8f8f2 0%, #0d9488 100%)"
  },
  {
    "Id": "breast-care-pink",
    "Name": "Breast Care Pink",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #fde9f1 0%, #db2777 100%)"
  },
  {
    "Id": "pediatric-ward",
    "Name": "Pediatric Ward",
    "Kind": "light",
    "Swatch": "linear-gradient(135deg, #eef4ff 0%, #7c3aed 100%)"
  },
  {
    "Id": "oncology-night",
    "Name": "Oncology Ward",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #26102a 0%, #c084fc 100%)"
  },
  {
    "Id": "emergency-bay",
    "Name": "Emergency Bay",
    "Kind": "dark",
    "Swatch": "linear-gradient(135deg, #2b0a0e 0%, #ef4444 100%)"
  }
];

// The author's featured projects promoted inside the catalog's About view.
const FeaturedProjects = [
  {
    "Name": "Advanced Vision Architecture Pipeline",
    "Url": "https://github.com/HossamBalaha/Advanced-Vision-Architecture-Classification-and-Analysis-Pipeline",
    "Pitch": "A production-grade PyTorch pipeline covering 30+ vision architectures (ViTs, CNNs, KANs, hybrids) with an explainable-AI suite."
  },
  {
    "Name": "HMB Helpers Package",
    "Url": "https://github.com/HossamBalaha/HMB-Helpers-Package",
    "Pitch": "Tested Python utility modules that speed up research in computer vision, deep learning, and text analytics (PyTorch and TensorFlow)."
  },
  {
    "Name": "AnatoLab",
    "Url": "https://github.com/HossamBalaha/AnatoLab",
    "Pitch": "An anatomy and physiology study environment with real-body 3D, live labs, quiz modes, and a classroom, for browser and desktop."
  },
  {
    "Name": "HViT Medical",
    "Url": "https://github.com/HossamBalaha/HViT-Medical",
    "Pitch": "The code for the HViT medical imaging paper — hierarchical vision transformers with explainability for clinical images."
  },
  {
    "Name": "HMBD v1",
    "Url": "https://github.com/HossamBalaha/HMBD-v1",
    "Pitch": "An Arabic historical handwritten text dataset built for recognition and analysis research."
  }
];

// The keyboard shortcuts the catalog ships, shown in the settings and the palette footer.
const ShortcutsList = [
  {"Keys": "Ctrl + K", "Action": "Open the command palette"},
  {"Keys": "/", "Action": "Focus the search field"},
  {"Keys": "Esc", "Action": "Close the topmost layer (palette, dialog, or menu)"},
  {"Keys": "Arrow Keys", "Action": "Move within menus, lists, and palette results"},
  {"Keys": "Enter", "Action": "Open the focused row, item, or command"},
  {"Keys": "?", "Action": "Open the keyboard shortcuts reference"},
  {"Keys": "T", "Action": "Cycle between the light and dark themes"}
];

// The settings schema: every row that appears in the dialog, its tab, its
// control shape, its options, and its default — the flat search and the
// import/export validation all read THIS table.
const SettingsSchema = [
  {
    "Id": "Theme",
    "Tab": "Appearance",
    "Name": "Interface theme",
    "Hint": "The color palette of every surface; System follows the OS preference.",
    "Control": "theme",
    "Default": "modern-light"
  },
  {
    "Id": "TextScale",
    "Tab": "Appearance",
    "Name": "Text size",
    "Hint": "Make the whole interface smaller or larger, from 90% up to 130%.",
    "Control": "select",
    "Options": [{"Value": "90", "Label": "90%"}, {"Value": "100", "Label": "100% (default)"}, {
      "Value": "110",
      "Label": "110%"
    }, {"Value": "125", "Label": "125%"}, {"Value": "130", "Label": "130%"}],
    "Default": "100"
  },
  {
    "Id": "Density",
    "Tab": "Appearance",
    "Name": "Layout density",
    "Hint": "Comfortable spacing, or a compact layout that fits more rows on screen.",
    "Control": "select",
    "Options": [{"Value": "comfortable", "Label": "Comfortable (default)"}, {"Value": "compact", "Label": "Compact"}],
    "Default": "comfortable"
  },
  {
    "Id": "ShowEmojiIcons",
    "Tab": "Appearance",
    "Name": "Show emoji icons",
    "Hint": "Show the small emoji icons (anatomy, modality, format) beside the labels — off gives a plain, text-only look.",
    "Control": "switch",
    "Default": true
  },
  {
    "Id": "A11yHighContrast",
    "Tab": "Accessibility",
    "Name": "High contrast",
    "Hint": "Stronger borders and darker text everywhere, for easier reading.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yVisibleFocus",
    "Tab": "Accessibility",
    "Name": "Enhanced focus outline",
    "Hint": "Show a thicker focus ring on every control while navigating by keyboard.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yReduceMotion",
    "Tab": "Accessibility",
    "Name": "Reduce motion",
    "Hint": "Turn off animations and transitions. The system-level preference is honored automatically.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yReduceTransparency",
    "Tab": "Accessibility",
    "Name": "Reduce transparency",
    "Hint": "Render every translucent surface solid — no see-through panels.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yUnderlineLinks",
    "Tab": "Accessibility",
    "Name": "Underline links",
    "Hint": "Add a clear underline to every hyperlink so the links stand out.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yReadableSpacing",
    "Tab": "Accessibility",
    "Name": "Readable spacing",
    "Hint": "Relax the line height and word spacing for easier reading.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yDyslexiaFont",
    "Tab": "Accessibility",
    "Name": "Dyslexia-friendly font",
    "Hint": "Switch to a hyperlegible font stack with wider letter spacing.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yMuteColors",
    "Tab": "Accessibility",
    "Name": "Mute colors",
    "Hint": "Desaturate every surface for a calmer, low-stimulation palette.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yColorBlindPalette",
    "Tab": "Accessibility",
    "Name": "Color-blind safe palette",
    "Hint": "Swap the red/green status colors for a blue/orange color-blind-safe pair.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yLargeTargets",
    "Tab": "Accessibility",
    "Name": "Large click targets",
    "Hint": "Grow every interactive control to at least 44 pixels, easier to tap and click.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yAlignedNumbers",
    "Tab": "Accessibility",
    "Name": "Aligned numbers",
    "Hint": "Align the numeric columns with tabular figures for easier comparison.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "A11yScreenReaderMode",
    "Tab": "Accessibility",
    "Name": "Screen reader descriptions",
    "Hint": "Add extra helper descriptions to the controls for assistive technology.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "DefaultView",
    "Tab": "Table and Data",
    "Name": "Default view",
    "Hint": "The layout the catalog opens with — the card grid, the mini grid, the compact list, the organ or task groups, or the table.",
    "Control": "select",
    "Options": [{"Value": "cards", "Label": "Cards (default)"}, {
      "Value": "mini",
      "Label": "Mini cards"
    }, {"Value": "compact", "Label": "Compact list"}, {"Value": "organ", "Label": "Grouped by organ"}, {
      "Value": "task",
      "Label": "Grouped by task"
    }, {"Value": "host", "Label": "Grouped by host"}, {"Value": "az", "Label": "A–Z index"}, {
      "Value": "table",
      "Label": "Table"
    }],
    "Default": "cards"
  },
  {
    "Id": "PageSize",
    "Tab": "Table and Data",
    "Name": "Rows per page",
    "Hint": "How many datasets one table page shows (15 by default).",
    "Control": "select",
    "Options": [{"Value": "15", "Label": "15 rows"}, {"Value": "25", "Label": "25 rows"}, {
      "Value": "50",
      "Label": "50 rows"
    }, {"Value": "100", "Label": "100 rows"}, {"Value": "1000", "Label": "All rows"}],
    "Default": "15"
  },
  {
    "Id": "DefaultSort",
    "Tab": "Table and Data",
    "Name": "Default sort",
    "Hint": "The ordering applied when the catalog loads.",
    "Control": "select",
    "Options": [{"Value": "name-asc", "Label": "Name, A to Z"}, {
      "Value": "name-desc",
      "Label": "Name, Z to A"
    }, {"Value": "accessed-desc", "Label": "Last accessed, newest first"}, {
      "Value": "accessed-asc",
      "Label": "Last accessed, oldest first"
    }, {"Value": "organ-asc", "Label": "Anatomy, A to Z"}, {"Value": "modality-asc", "Label": "Modality, A to Z"}],
    "Default": "name-asc"
  },
  {
    "Id": "StickyHeader",
    "Tab": "Table and Data",
    "Name": "Sticky table header",
    "Hint": "Keep the column headers visible while the table scrolls.",
    "Control": "switch",
    "Default": true
  },
  {
    "Id": "HighlightMatches",
    "Tab": "Behavior",
    "Name": "Highlight search matches",
    "Hint": "Mark the matched search terms inside the table rows.",
    "Control": "switch",
    "Default": true
  },
  {
    "Id": "RememberFilters",
    "Tab": "Behavior",
    "Name": "Remember filters between visits",
    "Hint": "Restore the search, facets, and sort from the URL when the catalog reopens.",
    "Control": "switch",
    "Default": true
  },
  {
    "Id": "ConfirmReset",
    "Tab": "Behavior",
    "Name": "Confirm before clearing filters",
    "Hint": "Ask before a reset removes an active filter set.",
    "Control": "switch",
    "Default": false
  },
  {
    "Id": "OpenInNewTab",
    "Tab": "Behavior",
    "Name": "Open dataset pages in a new tab",
    "Hint": "Open the full dataset pages and source links in a new tab instead of the current one.",
    "Control": "switch",
    "Default": true
  }
];

// The settings tab definitions in rail order.
const SettingsTabs = [
  {"Id": "Appearance", "Icon": "🎨", "Name": "Appearance"},
  {"Id": "Accessibility", "Icon": "♿", "Name": "Accessibility"},
  {"Id": "Table and Data", "Icon": "🗂️", "Name": "Table and Data"},
  {"Id": "Behavior", "Icon": "⚙️", "Name": "Behavior"},
  {"Id": "Shortcuts", "Icon": "⌨️", "Name": "Shortcuts"},
  {"Id": "About", "Icon": "ℹ️", "Name": "About"}
];

// The facet group definitions: the data field each group filters on.
const FacetGroups = [
  {"Id": "Tasks", "Title": "Tasks", "Field": "Tasks", "Icon": "🎯"},
  {"Id": "Modalities", "Title": "Modalities", "Field": "ModalityLabel", "Icon": "📡"},
  {"Id": "Anatomy", "Title": "Anatomy and Organs", "Field": "AnatomyLabel", "Icon": "🫀"},
  {"Id": "ClassTypes", "Title": "Class Structure", "Field": "ClassType", "Icon": "🏷️"},
  {"Id": "Hosts", "Title": "Source Hosts", "Field": "SourceHost", "Icon": "🔗"}
];

// The sortable column definitions for the table header.
const SortColumns = [
  {"Id": "name", "Label": "Dataset", "Field": "CatalogName"},
  {"Id": "organ", "Label": "Anatomy", "Field": "AnatomyLabel"},
  {"Id": "modality", "Label": "Modality", "Field": "ModalityLabel"},
  {"Id": "classes", "Label": "Classes", "Field": "ClassType"},
  {"Id": "accessed", "Label": "Last Accessed", "Field": "AccessedDate"}
];

// The toggleable column inventory (the Dataset column always stays).
const OptionalColumns = [
  {"Id": "Index", "Label": "#"},
  {"Id": "Anatomy", "Label": "Anatomy"},
  {"Id": "Modality", "Label": "Modality"},
  {"Id": "Tasks", "Label": "Tasks"},
  {"Id": "Classes", "Label": "Classes"},
  {"Id": "Accessed", "Label": "Last Accessed"}
];

// The month name map for parsing the catalog's access dates.
const MonthNames = {
  "January": 0,
  "February": 1,
  "March": 2,
  "April": 3,
  "May": 4,
  "June": 5,
  "July": 6,
  "August": 7,
  "September": 8,
  "October": 9,
  "November": 10,
  "December": 11
};

// The storage keys the application owns.
const StorageKeys = {
  "Settings": "MedicalDatasetsSettings",
  "Columns": "MedicalDatasetsColumns",
  "Recents": "MedicalDatasetsPaletteRecents"
};

/* ============================================================================
   2. The shared utilities
   ========================================================================== */

// Escape a raw string for safe HTML interpolation.
function EscapeHtml(value) {
  // Replace every HTML-significant character with its entity.
  return String(value == null ? "" : value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

// Wrap every case-insensitive occurrence of the query inside the escaped text with a highlight mark.
function HighlightText(escapedText, query) {
  // Bail out when there is nothing to highlight.
  if (!query || query.length < 2) {
    return escapedText;
  }
  // Escape the query for the regex source and match it case-insensitively.
  const pattern = query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return escapedText.replace(new RegExp("(" + pattern + ")", "gi"), "<mark>$1</mark>");
}

// Debounce a callback by the given delay in milliseconds.
function Debounce(callback, delayMs) {
  // Keep the pending timer in the closure.
  let timerId = null;
  // Return the debounced wrapper.
  return function (...args) {
    // Clear any previously scheduled call.
    clearTimeout(timerId);
    // Schedule the callback after the quiet period.
    timerId = setTimeout(() => callback.apply(this, args), delayMs);
  };
}

// Score how well a candidate string matches a query (higher is better, 0 means no match).
function FuzzyScore(query, candidate) {
  // Reject empty queries and empty candidates.
  if (!query) {
    return 1;
  }
  // Work on a shared lowercase view of both strings.
  const needle = query.toLowerCase();
  const haystack = candidate.toLowerCase();
  // Prepare the scoring state.
  let score = 0;
  let index = 0;
  let streak = 0;
  // Walk the candidate once and consume the query characters in order.
  for (let i = 0; i < haystack.length && index < needle.length; i++) {
    if (haystack[i] === needle[index]) {
      // Reward the match and reward consecutive runs.
      score += 1 + streak * 2;
      streak += 1;
      index += 1;
    } else {
      // A miss breaks the consecutive run.
      streak = 0;
    }
  }
  // Return zero when the query was not fully consumed.
  if (index < needle.length) {
    return 0;
  }
  // Reward a candidate that starts with the query.
  if (haystack.startsWith(needle)) {
    score += needle.length * 2;
  }
  // Reward shorter candidates slightly so exact hits rank above verbose ones.
  score += Math.max(0, 12 - (haystack.length - needle.length)) * 0.25;
  // Return the final score.
  return score;
}

// Parse a catalog access date like "June 20, 2026" into a timestamp.
function ParseAccessedDate(text) {
  // Reject missing values.
  if (!text) {
    return 0;
  }
  // Match the "Month D, YYYY" shape with its possible comma-less day.
  const match = /^([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})$/.exec(String(text).trim());
  if (!match || !(match[1] in MonthNames)) {
    return 0;
  }
  // Assemble the timestamp from the parsed parts.
  return new Date(Number(match[3]), MonthNames[match[1]], Number(match[2])).getTime();
}

// Format an integer with thousands separators.
function FormatNumber(value) {
  // Localize the integer with the browser's grouping.
  return Number(value).toLocaleString("en-US");
}

// Copy a text to the clipboard and toast the outcome.
function CopyToClipboard(text, message) {
  // Use the async clipboard API and fall back to the legacy selection path.
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(() => ShowToast(message || "Copied to clipboard."), () => ShowToast("Copy failed — the browser blocked clipboard access.", true));
    return;
  }
  // Prepare the hidden textarea for the legacy path.
  const helper = document.createElement("textarea");
  helper.value = text;
  helper.setAttribute("readonly", "true");
  helper.style.position = "fixed";
  helper.style.opacity = "0";
  document.body.appendChild(helper);
  helper.select();
  // Attempt the legacy copy command.
  const succeeded = document.execCommand("copy");
  document.body.removeChild(helper);
  ShowToast(succeeded ? (message || "Copied to clipboard.") : "Copy failed — the browser blocked clipboard access.", !succeeded);
}

// Show a toast notification with an optional error tone.
function ShowToast(message, isError) {
  // Locate the toast container.
  const container = document.getElementById("ToastContainer");
  if (!container) {
    return;
  }
  // Build the toast element.
  const toast = document.createElement("div");
  toast.className = "toast";
  toast.setAttribute("role", "status");
  if (isError) {
    toast.style.background = "var(--DangerColor)";
    toast.style.color = "#ffffff";
  }
  toast.textContent = message;
  // Mount it and schedule its removal.
  container.appendChild(toast);
  setTimeout(() => {
    // Fade out before the removal so the stack never jumps.
    toast.style.transition = "opacity 0.25s ease";
    toast.style.opacity = "0";
    setTimeout(() => toast.remove(), 260);
  }, 2200);
}

// Trigger a browser download for a generated text file.
function DownloadTextFile(fileName, content, mimeType) {
  // Build the blob and object URL.
  const blob = new Blob([content], {"type": mimeType + ";charset=utf-8"});
  const url = URL.createObjectURL(blob);
  // Trigger the download through a temporary anchor.
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = fileName;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  // Release the object URL.
  setTimeout(() => URL.revokeObjectURL(url), 1500);
}

// Download a JSON file of the current settings.
function DownloadJsonFile(fileName, content) {
  // Delegate to the shared text download with the JSON type.
  DownloadTextFile(fileName, JSON.stringify(content, null, 2), "application/json");
}

/* ============================================================================
   3. The settings engine (load, apply, persist)
   ========================================================================== */

// Read the persisted settings and fill any missing key with its schema default.
function LoadSettings() {
  // Start from the schema defaults.
  const defaults = {};
  for (const row of SettingsSchema) {
    defaults[row.Id] = row.Default;
  }
  // Read the persisted copy.
  try {
    const raw = localStorage.getItem(StorageKeys.Settings);
    if (raw) {
      const parsed = JSON.parse(raw);
      // Merge only known keys so an imported payload cannot inject unknown state.
      for (const row of SettingsSchema) {
        if (row.Id in parsed) {
          defaults[row.Id] = parsed[row.Id];
        }
      }
    }
  } catch (error) {
    console.warn("Settings could not be read; defaults apply.", error);
  }
  // Validate every select against its option list: a stale stored value (from
  // an older release, like the pre-15-defaults rows-per-page) falls back to
  // the schema default instead of persisting forever.
  for (const row of SettingsSchema) {
    if (row.Control === "select" && Array.isArray(row.Options) && !row.Options.some((option) => String(option.Value) === String(defaults[row.Id]))) {
      defaults[row.Id] = row.Default;
    }
  }
  // Return the merged settings.
  return defaults;
}

// Persist the settings map.
function SaveSettings(settings) {
  // Write the JSON copy into local storage, degrading to the in-memory copy when the store is blocked.
  try {
    localStorage.setItem(StorageKeys.Settings, JSON.stringify(settings));
  } catch (error) {
    // A restricted context (some file-system or private sessions) keeps this session's choice in memory only.
    console.warn("Settings could not be persisted; the choice applies for this visit only.", error);
  }
}

// Resolve the effective theme id, expanding the explicit System choice.
function ResolveTheme(themeId) {
  // Follow the OS preference only when the user explicitly chose System.
  if (themeId === "system") {
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    return prefersDark ? "modern-dark" : "modern-light";
  }
  // Return the chosen theme unchanged.
  return themeId;
}

// Apply the full settings map to the document root (theme, scale, a11y classes).
function ApplySettingsToDocument(settings) {
  // Resolve and set the theme attribute.
  document.documentElement.setAttribute("data-theme", ResolveTheme(settings.Theme));
  // Apply the text scale attribute.
  document.documentElement.setAttribute("data-textscale", String(settings.TextScale));
  // Apply the density class.
  document.documentElement.classList.toggle("DensityCompact", settings.Density === "compact");
  // Apply the sticky-header opt-out class.
  document.documentElement.classList.toggle("NoStickyHeader", settings.StickyHeader === false);
  // Apply every accessibility switch as a root class so the overlays stack freely.
  const switchMap = {
    "A11yHighContrast": "A11yHighContrast",
    "A11yVisibleFocus": "A11yVisibleFocus",
    "A11yReduceMotion": "A11yReduceMotion",
    "A11yReduceTransparency": "A11yReduceTransparency",
    "A11yUnderlineLinks": "A11yUnderlineLinks",
    "A11yReadableSpacing": "A11yReadableSpacing",
    "A11yDyslexiaFont": "A11yDyslexiaFont",
    "A11yMuteColors": "A11yMuteColors",
    "A11yColorBlindPalette": "A11yColorBlind",
    "A11yLargeTargets": "A11yLargeTargets",
    "A11yAlignedNumbers": "A11yAlignedNumbers",
    "A11yScreenReaderMode": "A11yScreenReaderMode"
  };
  for (const [settingId, className] of Object.entries(switchMap)) {
    document.documentElement.classList.toggle(className, settings[settingId] === true);
  }
}

// The module-level settings state the whole app reads.
let AppSettings = LoadSettings();

// Apply the settings once at startup so the first paint already matches.
ApplySettingsToDocument(AppSettings);

// Follow the OS preference live while the System choice is active.
if (window.matchMedia) {
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => {
    if (AppSettings.Theme === "system") {
      document.documentElement.setAttribute("data-theme", ResolveTheme("system"));
    }
  });
}

/* ============================================================================
   The shared chrome wiring (the theme quick menu and the back-to-top button)
   ========================================================================== */

// Populate the theme quick menu from the theme registry (the single source).
function RenderThemeMenu() {
  // Resolve the menu container.
  const menu = document.getElementById("ThemeMenu");
  if (!menu) {
    return;
  }
  // Group the registry into its light and dark sections.
  const lightThemes = ThemeRegistry.filter((theme) => theme.Kind === "light");
  const darkThemes = ThemeRegistry.filter((theme) => theme.Kind === "dark");
  // The currently applied theme, so the menu can mark the active choice.
  const currentTheme = document.documentElement.getAttribute("data-theme") || "";
  // Render one section per group, with the swatch colors carried as data attributes.
  const renderSection = (title, themes) =>
    '<div class="popover-menu">' +
    '<div class="popover-group-title">' + title + "</div>" +
    themes.map((theme) => '<button type="button" data-theme-choice="' + theme.Id + '" aria-pressed="' + (currentTheme === theme.Id) + '"' + (currentTheme === theme.Id ? ' class="is-active"' : "") + ' title="Use the ' + EscapeHtml(theme.Name) + ' theme"><span class="popover-swatch" data-swatch="' + theme.Swatch + '"></span>' + EscapeHtml(theme.Name) + (currentTheme === theme.Id ? '<span class="popover-check" aria-hidden="true">✓</span>' : "") + "</button>").join("") +
    "</div>";
  // Assemble the menu with the system choice on top.
  menu.innerHTML =
    '<div class="popover-menu"><button type="button" data-theme-choice="system" title="Follow the operating system color scheme"><span class="popover-swatch" data-swatch="linear-gradient(135deg, #0d9488 50%, #14222a 50%)"></span>🖥️ Follow system</button></div>' +
    renderSection("Light", lightThemes) +
    renderSection("Dark", darkThemes);
  // Apply the swatch colors through the CSS object model — the content security policy blocks inline style attributes.
  menu.querySelectorAll("[data-swatch]").forEach((element) => {
    element.style.background = element.getAttribute("data-swatch");
  });
}

// Quick-toggle between the light and dark theme variants.
function QuickToggleTheme() {
  // Choose the counterpart of the current effective theme.
  const current = ResolveTheme(AppSettings.Theme);
  const darkIds = ThemeRegistry.filter((theme) => theme.Kind === "dark").map((theme) => theme.Id);
  // Flip to the default dark theme when light, and back to the default light theme when dark.
  AppSettings.Theme = darkIds.includes(current) ? "modern-light" : "modern-dark";
  // Persist and apply the choice.
  SaveSettings(AppSettings);
  ApplySettingsToDocument(AppSettings);
}

// Toggle the theme quick menu popover.
function ToggleThemeMenu() {
  // Resolve the menu container.
  const menu = document.getElementById("ThemeMenu");
  if (!menu) {
    return;
  }
  // Flip the open state.
  const willOpen = menu.hidden;
  menu.hidden = !willOpen;
  menu.setAttribute("aria-hidden", String(!willOpen));
  // Sync the trigger's expanded state.
  const trigger = document.getElementById("ThemeMenuButton");
  if (trigger) {
    trigger.setAttribute("aria-expanded", String(willOpen));
  }
  // Focus the first theme button when opening.
  if (willOpen) {
    const firstButton = menu.querySelector("button");
    if (firstButton) {
      firstButton.focus();
    }
  }
}

// Close the theme quick menu and restore its trigger.
function CloseThemeMenu(refocusTrigger) {
  // Hide the menu.
  const menu = document.getElementById("ThemeMenu");
  if (menu && !menu.hidden) {
    menu.hidden = true;
    menu.setAttribute("aria-hidden", "true");
    // Refocus the trigger so keyboard users are never stranded.
    if (refocusTrigger) {
      const trigger = document.getElementById("ThemeMenuButton");
      if (trigger) {
        trigger.focus();
      }
    }
  }
}

// Wire the theme quick menu: the trigger, the choices, and the keyboard roving.
function WireThemeMenu() {
  // Populate the menu from the registry once.
  RenderThemeMenu();
  // The quick menu trigger.
  const themeButton = document.getElementById("ThemeMenuButton");
  if (themeButton) {
    themeButton.addEventListener("click", () => ToggleThemeMenu());
  }
  // The theme menu choices.
  const themeMenu = document.getElementById("ThemeMenu");
  if (themeMenu) {
    themeMenu.addEventListener("click", (event) => {
      const choice = event.target.closest("[data-theme-choice]");
      if (choice) {
        AppSettings.Theme = choice.getAttribute("data-theme-choice");
        SaveSettings(AppSettings);
        ApplySettingsToDocument(AppSettings);
        CloseThemeMenu(true);
      }
    });
    // The roving arrow keys inside the menu.
    themeMenu.addEventListener("keydown", (event) => {
      const buttons = [...themeMenu.querySelectorAll("button")];
      const currentIndex = buttons.indexOf(document.activeElement);
      if (event.key === "ArrowDown") {
        event.preventDefault();
        buttons[(currentIndex + 1 + buttons.length) % buttons.length].focus();
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        buttons[(currentIndex - 1 + buttons.length) % buttons.length].focus();
      }
    });
    // Escape closes the menu and restores the trigger.
    themeMenu.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        event.stopPropagation();
        CloseThemeMenu(true);
      }
    });
  }
  // Close the menu on the outside click.
  document.addEventListener("click", (event) => {
    const menu = document.getElementById("ThemeMenu");
    if (menu && !menu.hidden && !event.target.closest("#ThemeMenu") && !event.target.closest("#ThemeMenuButton")) {
      CloseThemeMenu(false);
    }
  });
}

// Wire the back-to-top button: it appears only after the MAIN page scrolls past 300px.
function WireBackToTop() {
  // Resolve the button.
  const backToTop = document.getElementById("BackToTop");
  if (!backToTop) {
    return;
  }
  // The click scrolls the main page to the top.
  backToTop.addEventListener("click", () => window.scrollTo({"top": 0, "behavior": "smooth"}));
  // The scroll listener reacts only to the main page scroll, debounced through a frame.
  let scrollTick = false;
  window.addEventListener("scroll", () => {
    if (scrollTick) {
      return;
    }
    scrollTick = true;
    window.requestAnimationFrame(() => {
      // Check the primary viewport scroll position, never a child element's.
      const scrolled = window.scrollY || document.documentElement.scrollTop;
      backToTop.classList.toggle("is-visible", scrolled > 300);
      scrollTick = false;
    });
  }, {"passive": true});
}
