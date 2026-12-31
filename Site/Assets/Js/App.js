/* ============================================================================
   Medical AI Datasets — App.js
   The catalog application: the theme and accessibility engines, the settings
   dialog with its draft-until-save model, the faceted data pipeline, the table
   and card renderers, the command palette, the export utilities, and the
   URL-addressable view state. Loaded deferred by index.html.
   ========================================================================== */

"use strict";

/* ============================================================================
   The constants, the utilities, and the settings engine live in Shared.js,
   loaded before this file: the catalog, the generated dataset pages, and the
   404 page all read the same single registry.
   ========================================================================== */

/* ============================================================================
   4. The application state
   ========================================================================== */

// The dataset records loaded from the data file.
let AppData = [];
// The current view state object.
const AppState = {
  "View": "catalog",
  "Query": "",
  "Facets": {"Tasks": [], "Modalities": [], "Anatomy": [], "ClassTypes": [], "Hosts": []},
  "Sort": "name-asc",
  "Layout": "cards",
  "Page": 1,
  "PageSize": 15,
  "Columns": LoadColumnVisibility(),
  "FocusedDataset": null
};

// Read the persisted column visibility map.
function LoadColumnVisibility() {
  // Every optional column starts visible.
  const defaults = {};
  for (const column of OptionalColumns) {
    defaults[column.Id] = true;
  }
  // Merge the persisted copy over the defaults.
  try {
    const raw = localStorage.getItem(StorageKeys.Columns);
    if (raw) {
      const parsed = JSON.parse(raw);
      for (const column of OptionalColumns) {
        if (column.Id in parsed) {
          defaults[column.Id] = !!parsed[column.Id];
        }
      }
    }
  } catch (error) {
    console.warn("Column visibility could not be read; defaults apply.", error);
  }
  // Return the merged map.
  return defaults;
}

// Persist the column visibility map.
function SaveColumnVisibility(columns) {
  // Write the JSON copy into local storage, degrading to the in-memory copy when the store is blocked.
  try {
    localStorage.setItem(StorageKeys.Columns, JSON.stringify(columns));
  } catch (error) {
    // The choice applies for this visit only.
  }
}

/* ============================================================================
   5. The data pipeline (normalize, filter, sort, paginate)
   ========================================================================== */

// Normalize every loaded record with the derived fields the app needs.
function NormalizeRecords(rawRecords) {
  // Map every record into its normalized working shape.
  return rawRecords.map((record) => {
    // Copy the record so the raw data stays immutable.
    const item = {...record};
    // Attach the flat facet fields the pipeline reads.
    item.AnatomyLabel = (item.Anatomy && item.Anatomy.Label) || "";
    item.AnatomyTitle = (item.Anatomy && item.Anatomy.Title) || "";
    item.AnatomyIcon = (item.Anatomy && item.Anatomy.Icon) || "";
    item.ModalityLabel = (item.Modality && item.Modality.Label) || "";
    item.ModalityTitle = (item.Modality && item.Modality.Title) || "";
    item.ModalityIcon = (item.Modality && item.Modality.Icon) || "";
    item.AccessedDate = ParseAccessedDate(item.LastAccessed);
    // Precompute the lowercase haystack the search scans.
    item.SearchHaystack = [item.CatalogName, item.Title, item.AnatomyLabel, item.AnatomyTitle, item.ModalityLabel, item.ModalityTitle, (item.Tasks || []).join(" "), item.ClassType, item.Classes, item.SourceHost, item.Slug, item.AvailabilityNote].filter(Boolean).join(" ").toLowerCase();
    // Return the normalized item.
    return item;
  });
}

// Check whether a record matches the query across its haystack.
function MatchesQuery(item, query) {
  // An empty query matches everything.
  if (!query) {
    return true;
  }
  // Match every space-separated term so multi-word queries narrow instead of fail.
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  for (const term of terms) {
    if (!item.SearchHaystack.includes(term)) {
      return false;
    }
  }
  // Every term matched.
  return true;
}

// Check whether a record matches the active facet groups (AND across groups, OR within a group).
function MatchesFacets(item, facets) {
  // Test every facet group that carries selections.
  for (const group of FacetGroups) {
    const selection = facets[group.Id];
    if (!selection || selection.length === 0) {
      continue;
    }
    // Read the record's value for the group's field.
    const value = group.Field === "Tasks" ? (item.Tasks || []) : [item[group.Field] || ""];
    // The record must carry at least one selected value.
    if (!value.some((candidate) => selection.includes(candidate))) {
      return false;
    }
  }
  // Every active group matched.
  return true;
}

// Apply the query and facet filters over the dataset.
function ComputeFiltered() {
  // Filter the normalized records by the query and the facets.
  return AppData.filter((item) => MatchesQuery(item, AppState.Query) && MatchesFacets(item, AppState.Facets));
}

// Sort a record list by the active sort id.
function SortRecords(items, sortId) {
  // Copy before sorting so the source order stays stable.
  const sorted = [...items];
  // Resolve the sort definition and its direction.
  const [key, direction] = String(sortId).split("-");
  const column = SortColumns.find((entry) => entry.Id === key) || SortColumns[0];
  const sign = direction === "desc" ? -1 : 1;
  // Sort with the collator for natural name ordering.
  const collator = new Intl.Collator("en", {"sensitivity": "base"});
  sorted.sort((a, b) => {
    // The accessed column compares its parsed timestamps.
    if (column.Id === "accessed") {
      return sign * (a.AccessedDate - b.AccessedDate);
    }
    // Every other column compares its text field.
    return sign * collator.compare(String(a[column.Field] || ""), String(b[column.Field] || ""));
  });
  // Return the sorted copy.
  return sorted;
}

// Compute the current page slice of the filtered and sorted records.
function ComputePage(filtered) {
  // The All option bypasses the slicing.
  if (AppState.PageSize >= 1000) {
    return filtered;
  }
  // Slice the requested page out of the sorted list.
  const start = (AppState.Page - 1) * AppState.PageSize;
  return filtered.slice(start, start + AppState.PageSize);
}

// Count the distinct values of a facet field across the dataset.
function ComputeFacetCounts(field) {
  // Tally every value the field carries.
  const counts = new Map();
  for (const item of AppData) {
    const values = field === "Tasks" ? (item.Tasks || []) : [item[field] || ""];
    for (const value of values) {
      if (value) {
        counts.set(value, (counts.get(value) || 0) + 1);
      }
    }
  }
  // Return the tallies sorted by count then name.
  return [...counts.entries()].sort((a, b) => (b[1] - a[1]) || a[0].localeCompare(b[0]));
}

/* ============================================================================
   6. The URL-addressable state
   ========================================================================== */

// Encode the current view state into the location hash.
function WriteUrlState() {
  // Assemble the hash parts from the non-default state values.
  const parts = [];
  if (AppState.Query) {
    parts.push("q=" + encodeURIComponent(AppState.Query));
  }
  for (const group of FacetGroups) {
    if (AppState.Facets[group.Id].length > 0) {
      parts.push(group.Id.toLowerCase() + "=" + encodeURIComponent(AppState.Facets[group.Id].join(",")));
    }
  }
  if (AppState.Sort !== "name-asc") {
    parts.push("sort=" + AppState.Sort);
  }
  if (AppState.Layout !== "cards") {
    parts.push("view=" + AppState.Layout);
  }
  if (AppState.Page > 1) {
    parts.push("page=" + AppState.Page);
  }
  if (AppState.FocusedDataset) {
    parts.push("d=" + encodeURIComponent(AppState.FocusedDataset));
  }
  // Replace the hash without polluting the history stack.
  const hash = parts.length > 0 ? "#" + parts.join("&") : "";
  history.replaceState(null, "", location.pathname + location.search + hash);
  // Remember the live state so the dataset pages' back links can return to it.
  try {
    sessionStorage.setItem("CatalogViewHash", hash);
  } catch (error) {
    // Storage may be unavailable — the plain back link still works.
  }
}

// Remember the scroll position on the way out, so a history-based return from
// a dataset page lands exactly where the visitor left the table.
window.addEventListener("pagehide", () => {
  try {
    sessionStorage.setItem("CatalogScrollY", String(window.scrollY));
  } catch (error) {
    // Storage may be unavailable — the plain return still works.
  }
});

// Restore the remembered scroll position once, when arriving back from a
// dataset page on the same origin.
function RestoreReturnScroll() {
  try {
    const fromDatasetPage = document.referrer.indexOf("/Datasets/") !== -1;
    const savedScroll = Number(sessionStorage.getItem("CatalogScrollY"));
    if (fromDatasetPage && savedScroll > 0) {
      window.scrollTo(0, savedScroll);
    }
    sessionStorage.removeItem("CatalogScrollY");
  } catch (error) {
    // Storage may be unavailable — the return still works without it.
  }
}

// Restore the view state from the location hash.
function ReadUrlState() {
  // Parse the hash parameters once.
  const params = new URLSearchParams(location.hash.startsWith("#") ? location.hash.slice(1) : location.hash);
  // Read the query.
  AppState.Query = params.get("q") || "";
  // Read every facet group.
  for (const group of FacetGroups) {
    const raw = params.get(group.Id.toLowerCase());
    AppState.Facets[group.Id] = raw ? raw.split(",").filter(Boolean) : [];
  }
  // Read the sort, layout, and page.
  AppState.Sort = params.get("sort") || AppSettings.DefaultSort;
  AppState.Layout = params.get("view") || AppSettings.DefaultView;
  AppState.PageSize = Number(AppSettings.PageSize);
  const page = Number(params.get("page"));
  AppState.Page = page > 0 ? page : 1;
  // Remember the focused dataset for the modal to open.
  AppState.FocusedDataset = params.get("d");
}

// Animate the stat strip's numbers from zero to their values.
function AnimateStatsCountUp() {
  // Stand down when the motion is unwanted.
  if (document.documentElement.classList.contains("A11yReduceMotion") || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    return;
  }
  // Animate every numeric stat value with an eased count.
  document.querySelectorAll(".stat-value[data-count]").forEach((element) => {
    const target = parseInt(element.getAttribute("data-count"), 10);
    if (!Number.isFinite(target) || target <= 0) {
      return;
    }
    const startedAt = performance.now();
    const duration = 700;
    const step = (now) => {
      const progress = Math.min(1, (now - startedAt) / duration);
      const eased = 1 - Math.pow(1 - progress, 3);
      element.textContent = FormatNumber(Math.round(target * eased));
      if (progress < 1) {
        requestAnimationFrame(step);
      }
    };
    requestAnimationFrame(step);
  });
}

// Count the active filter values (query term plus every selected facet chip).
function CountActiveFilters() {
  // Sum the query and every facet selection.
  let total = AppState.Query ? 1 : 0;
  for (const group of FacetGroups) {
    total += AppState.Facets[group.Id].length;
  }
  // Return the total.
  return total;
}

// Clear every active filter and refresh the results.
function ClearAllFilters(skipConfirm) {
  // Honor the confirm-before-reset behavior setting.
  if (!skipConfirm && AppSettings.ConfirmReset && CountActiveFilters() > 0) {
    if (!window.confirm("Clear all active filters?")) {
      return;
    }
  }
  // Reset the state values.
  AppState.Query = "";
  for (const group of FacetGroups) {
    AppState.Facets[group.Id] = [];
  }
  AppState.Page = 1;
  // Refresh the toolbar and the results.
  RefreshToolbar();
  RefreshResults();
}

/* ============================================================================
   7. The renderers (stats, facets, table, cards, pagination)
   ========================================================================== */

// Render the stats strip and the modality distribution from the live data.
function RenderStats() {
  // Resolve the target containers.
  const statsStrip = document.getElementById("StatsStrip");
  if (!statsStrip) {
    return;
  }
  // Compute the headline numbers from the loaded data.
  const modalityCounts = ComputeFacetCounts("ModalityLabel");
  const anatomyCounts = ComputeFacetCounts("AnatomyLabel");
  const hostCounts = ComputeFacetCounts("SourceHost");
  const taskCounts = ComputeFacetCounts("Tasks");
  // Build the stat cards.
  const statCards = [
    {"Value": AppData.length, "Label": "Datasets"},
    {"Value": modalityCounts.length, "Label": "Modalities"},
    {"Value": anatomyCounts.length, "Label": "Anatomies"},
    {"Value": taskCounts.length, "Label": "Task Types"},
    {"Value": hostCounts.length, "Label": "Source Hosts"}
  ];
  // Render the stat cards (the value carries its count for the count-up).
  statsStrip.innerHTML = statCards.map((stat) => '<div class="stat-card"><span class="stat-value num" data-count="' + stat.Value + '">' + FormatNumber(stat.Value) + '</span><span class="stat-label">' + EscapeHtml(stat.Label) + "</span></div>").join("");
  // Animate the numbers from zero unless the reader prefers reduced motion.
  AnimateStatsCountUp();
  // Compose the distribution segment palette from the accent hue rotations.
  const palette = ["#0e7490", "#0891b2", "#14b8a6", "#2563eb", "#3b82f6", "#6366f1", "#8b5cf6", "#d946ef", "#db2777", "#ea580c", "#d97706", "#10b981"];
  // Keep the top seven modalities and group the tail into Other.
  const top = modalityCounts.slice(0, 7);
  const tailTotal = modalityCounts.slice(7).reduce((sum, entry) => sum + entry[1], 0);
  const segments = top.map(([label, count], index) => ({label, count, color: palette[index % palette.length]}));
  if (tailTotal > 0) {
    segments.push({"label": "Other", "count": tailTotal, "color": palette[7]});
  }
  // Render the distribution row with its colors applied through the CSS object model (the CSP blocks inline style attributes).
  const distribution = document.createElement("div");
  distribution.className = "distribution-row";
  distribution.innerHTML = '<span class="distribution-title">Datasets by modality</span><div class="distribution-bars" role="img" aria-label="' + EscapeHtml(segments.map((segment) => segment.label + " " + segment.count).join(", ")) + '">' + segments.map((segment) => '<div class="distribution-segment" data-segment-color="' + segment.color + '" data-segment-weight="' + segment.count + '" title="' + EscapeHtml(segment.label + ": " + segment.count) + '"></div>').join("") + "</div>" +
    '<div class="distribution-legend">' + segments.map((segment) => '<span><span class="distribution-dot" data-segment-color="' + segment.color + '"></span>' + EscapeHtml(segment.label) + " (" + segment.count + ")</span>").join("") + "</div>";
  // Apply the per-segment colors and weights through the style properties the policy permits.
  distribution.querySelectorAll("[data-segment-color]").forEach((element) => {
    element.style.background = element.getAttribute("data-segment-color");
  });
  distribution.querySelectorAll("[data-segment-weight]").forEach((element) => {
    element.style.flexGrow = element.getAttribute("data-segment-weight");
  });
  // Mount the stats and the distribution.
  statsStrip.appendChild(distribution);
}

// Render the facet chip groups with their live counts.
function RenderFacets() {
  // Resolve the facet panel container.
  const panel = document.getElementById("FacetPanel");
  if (!panel) {
    return;
  }
  // Render every group in definition order.
  panel.innerHTML = FacetGroups.map((group) => {
    // Compute the group's value counts.
    const counts = ComputeFacetCounts(group.Field);
    // Render the chips with their selected state.
    const chips = counts.map(([value, count]) => {
      const isActive = AppState.Facets[group.Id].includes(value);
      return '<button type="button" class="facet-chip' + (isActive ? " is-active" : "") + '" aria-pressed="' + isActive + '" data-facet-group="' + group.Id + '" data-facet-value="' + EscapeHtml(value) + '" title="Filter by ' + EscapeHtml(value) + '">' + EscapeHtml(value) + ' <span class="chip-count num">' + count + "</span></button>";
    }).join("");
    // Assemble the group.
    return '<section class="facet-group" id="FacetGroup-' + group.Id + '" aria-label="Filter by ' + EscapeHtml(group.Title) + '"><header class="facet-group-header"><span class="facet-group-icon" aria-hidden="true">' + group.Icon + '</span><span class="facet-group-title">' + EscapeHtml(group.Title) + '</span><span class="facet-count-badge num">' + counts.length + ' values</span></header><div class="facet-chips">' + chips + "</div></section>";
  }).join("");
}

// Build the task badge cells for a record.
function RenderTaskBadges(item) {
  // Map the record's task tokens to badges with tooltips.
  const badges = (item.Tasks || []).map((task) => '<span class="task-badge" title="' + EscapeHtml(task) + '">' + EscapeHtml(task) + "</span>");
  // Return the wrapped badges.
  return '<div class="task-badges">' + badges.join("") + "</div>";
}

// Build the source-status badge for a record whose source is no longer available.
function RenderAvailabilityBadge(item) {
  // Records without an availability note render nothing.
  if (!item.AvailabilityNote) {
    return "";
  }
  // The badge carries the full note as its tooltip.
  return '<span class="availability-badge" title="' + EscapeHtml(item.AvailabilityNote) + '">⚠️ No longer available</span>';
}

// Render one table row for a record.
function RenderTableRow(item, index) {
  // Precompute the highlight-aware name cell content.
  const showIcons = AppSettings.ShowEmojiIcons !== false;
  const iconHtml = showIcons ? '<span class="dataset-icon" aria-hidden="true">' + EscapeHtml(item.CatalogIcon || "") + "</span>" : "";
  const nameHtml = HighlightText(EscapeHtml(item.CatalogName), AppSettings.HighlightMatches !== false ? AppState.Query : "");
  // Screen reader mode gives the row link a verbose label with the row's
  // context, so the table reads meaningfully without the visual columns.
  const srLabel = document.documentElement.classList.contains("A11yScreenReaderMode") ? ' aria-label="' + EscapeHtml(item.CatalogName + " — " + (item.AnatomyLabel || "unspecified anatomy") + ", " + (item.ModalityLabel || "unspecified modality")) + '"' : "";
  // Compose the optional cells per the visibility map.
  const cells = [];
  if (AppState.Columns.Index) {
    cells.push('<td class="num">' + (index + 1) + "</td>");
  }
  cells.push('<td><span class="dataset-name-cell">' + iconHtml + '<a class="dataset-link" href="#d=' + encodeURIComponent(item.Slug) + '" data-slug="' + EscapeHtml(item.Slug) + '" title="Open the ' + EscapeHtml(item.CatalogName) + ' details"' + srLabel + '">' + nameHtml + "</a>" + RenderAvailabilityBadge(item) + "</span></td>");
  if (AppState.Columns.Anatomy) {
    cells.push('<td><span class="abbr-chip" title="' + EscapeHtml(item.AnatomyTitle || item.AnatomyLabel) + '">' + (showIcons ? EscapeHtml(item.AnatomyIcon) + " " : "") + EscapeHtml(item.AnatomyLabel) + "</span></td>");
  }
  if (AppState.Columns.Modality) {
    cells.push('<td><span class="abbr-chip" title="' + EscapeHtml(item.ModalityTitle || item.ModalityLabel) + '">' + (showIcons ? EscapeHtml(item.ModalityIcon) + " " : "") + EscapeHtml(item.ModalityLabel) + "</span></td>");
  }
  if (AppState.Columns.Tasks) {
    cells.push("<td>" + RenderTaskBadges(item) + "</td>");
  }
  if (AppState.Columns.Classes) {
    cells.push('<td><span class="class-badge" title="' + EscapeHtml(item.Classes) + '">' + EscapeHtml(item.ClassType) + "</span></td>");
  }
  if (AppState.Columns.Accessed) {
    cells.push('<td class="num">' + HighlightText(EscapeHtml(item.LastAccessed), AppSettings.HighlightMatches !== false ? AppState.Query : "") + "</td>");
  }
  // The source cell always renders.
  const target = AppSettings.OpenInNewTab !== false ? ' target="_blank" rel="noopener noreferrer"' : "";
  cells.push('<td><span class="source-cell"><a class="host-badge" href="' + EscapeHtml(item.SourceUrl) + '"' + target + ' title="Open the source repository">🔗 ' + EscapeHtml(item.SourceHost) + '</a><span class="row-actions"><button type="button" class="mini-btn" data-copy-url="' + EscapeHtml(item.SourceUrl) + '" title="Copy the source link" aria-label="Copy the source link of ' + EscapeHtml(item.CatalogName) + '">📋 Copy</button>' + (item.Bibtex ? '<button type="button" class="mini-btn" data-copy-bibtex="' + EscapeHtml(item.Slug) + '" title="Copy the BibTeX citation" aria-label="Copy the BibTeX citation of ' + EscapeHtml(item.CatalogName) + '">📚 Cite</button>' : "") + "</span></span></td>");
  // Assemble the row.
  return "<tr>" + cells.join("") + "</tr>";
}

// Render the data table with its header and pagination.
function RenderTable(filtered) {
  // Resolve the containers.
  const tableArea = document.getElementById("TableArea");
  const tableHead = document.getElementById("TableHead");
  const tableBody = document.getElementById("TableBody");
  if (!tableArea || !tableHead || !tableBody) {
    return;
  }
  // Compose the header cells per the visibility map and the active sort.
  const headerCells = [];
  if (AppState.Columns.Index) {
    headerCells.push('<th scope="col" class="col-index">#</th>');
  }
  headerCells.push('<th scope="col" tabindex="0" data-sort="name" aria-sort="' + SortAria("name") + '">Dataset <span class="sort-arrow">' + SortArrow("name") + "</span></th>");
  if (AppState.Columns.Anatomy) {
    headerCells.push('<th scope="col" tabindex="0" data-sort="organ" aria-sort="' + SortAria("organ") + '">Anatomy <span class="sort-arrow">' + SortArrow("organ") + "</span></th>");
  }
  if (AppState.Columns.Modality) {
    headerCells.push('<th scope="col" tabindex="0" data-sort="modality" aria-sort="' + SortAria("modality") + '">Modality <span class="sort-arrow">' + SortArrow("modality") + "</span></th>");
  }
  if (AppState.Columns.Tasks) {
    headerCells.push('<th scope="col">Tasks</th>');
  }
  if (AppState.Columns.Classes) {
    headerCells.push('<th scope="col" tabindex="0" data-sort="classes" aria-sort="' + SortAria("classes") + '">Classes <span class="sort-arrow">' + SortArrow("classes") + "</span></th>");
  }
  if (AppState.Columns.Accessed) {
    headerCells.push('<th scope="col" tabindex="0" data-sort="accessed" aria-sort="' + SortAria("accessed") + '">Last Accessed <span class="sort-arrow">' + SortArrow("accessed") + "</span></th>");
  }
  headerCells.push('<th scope="col">Source</th>');
  // Mount the header row.
  tableHead.innerHTML = "<tr>" + headerCells.join("") + "</tr>";
  // Render the page slice rows.
  const page = ComputePage(filtered);
  const startIndex = (AppState.Page - 1) * AppState.PageSize;
  tableBody.innerHTML = page.map((item, index) => RenderTableRow(item, startIndex + index)).join("");
  // Show or hide the empty state.
  document.getElementById("EmptyState").hidden = filtered.length > 0;
  // Render the pagination bar.
  RenderPagination(filtered.length);
}

// Resolve the aria-sort attribute for a column.
function SortAria(columnId) {
  // Read the active sort key.
  const [key, direction] = String(AppState.Sort).split("-");
  // Only the active column reports its direction.
  if (key !== columnId) {
    return "none";
  }
  return direction === "desc" ? "descending" : "ascending";
}

// Resolve the arrow glyph for a column header.
function SortArrow(columnId) {
  // Read the active sort key.
  const [key, direction] = String(AppState.Sort).split("-");
  // Only the active column shows its arrow.
  if (key !== columnId) {
    return "↕";
  }
  return direction === "desc" ? "▼" : "▲";
}

// Render one card for a record.
function RenderCard(item) {
  // Compose the card body from the record's facet fields.
  const showIcons = AppSettings.ShowEmojiIcons !== false;
  const target = AppSettings.OpenInNewTab !== false ? ' target="_blank" rel="noopener noreferrer"' : "";
  return '<article class="card">' +
    '<div class="card-header">' + (showIcons ? '<span class="card-icon" aria-hidden="true">' + EscapeHtml(item.CatalogIcon || "") + "</span>" : "") + '<h3 class="card-title"><a href="#d=' + encodeURIComponent(item.Slug) + '" data-slug="' + EscapeHtml(item.Slug) + '">' + HighlightText(EscapeHtml(item.CatalogName), AppSettings.HighlightMatches !== false ? AppState.Query : "") + "</a></h3>" + RenderAvailabilityBadge(item) + "</div>" +
    '<div class="card-meta">' +
    '<span class="meta-chip" title="' + EscapeHtml(item.AnatomyTitle) + '">' + (showIcons ? EscapeHtml(item.AnatomyIcon) + " " : "") + EscapeHtml(item.AnatomyLabel) + "</span>" +
    '<span class="meta-chip" title="' + EscapeHtml(item.ModalityTitle) + '">' + (showIcons ? EscapeHtml(item.ModalityIcon) + " " : "") + EscapeHtml(item.ModalityLabel) + "</span>" +
    '<span class="meta-chip">🏷️ ' + EscapeHtml(item.ClassType) + "</span>" +
    "</div>" +
    RenderTaskBadges(item) +
    '<div class="card-footer"><span>' + EscapeHtml(item.LastAccessed) + '</span><span class="row-actions"><a href="' + EscapeHtml(item.SourceUrl) + '"' + target + ' title="Open the source repository">🔗 ' + EscapeHtml(item.SourceHost) + "</a></span></div>" +
    "</article>";
}

// Render the card grid for the filtered records.
function RenderCards(filtered) {
  // Resolve the grid container.
  const grid = document.getElementById("CardGrid");
  if (!grid) {
    return;
  }
  // Render the page slice as cards.
  const page = ComputePage(filtered);
  grid.innerHTML = page.map((item) => RenderCard(item)).join("");
  // Show or hide the empty state.
  document.getElementById("EmptyState").hidden = filtered.length > 0;
  // Render the pagination bar.
  RenderPagination(filtered.length);
}

// Render the compact list: one dense row per dataset.
function RenderCompactList(filtered) {
  // Resolve the list container.
  const list = document.getElementById("CompactList");
  if (!list) {
    return;
  }
  // Render the page slice as rows.
  const page = ComputePage(filtered);
  const showIcons = AppSettings.ShowEmojiIcons !== false;
  list.innerHTML = page.map((item) => BuildCompactRow(item, showIcons, AppSettings.HighlightMatches !== false ? AppState.Query : "")).join("");
  // Show or hide the empty state.
  document.getElementById("EmptyState").hidden = filtered.length > 0;
  // Render the pagination bar.
  RenderPagination(filtered.length);
}

// Build one compact row (the compact list and the A–Z index share it).
function BuildCompactRow(item, showIcons, query) {
  // Compose the leading tasks label.
  const tasks = item.Tasks || [];
  const taskText = tasks.slice(0, 2).map(EscapeHtml).join(", ") + (tasks.length > 2 ? " +" + (tasks.length - 2) : "");
  return '<a class="compact-row" href="#d=' + encodeURIComponent(item.Slug) + '" data-slug="' + EscapeHtml(item.Slug) + '">' +
    '<span class="compact-name">' + HighlightText(EscapeHtml(item.CatalogName), query) + "</span>" +
    '<span class="compact-meta">' + (showIcons ? EscapeHtml(item.AnatomyIcon) + " " : "") + EscapeHtml(item.AnatomyLabel) + " · " + (showIcons ? EscapeHtml(item.ModalityIcon) + " " : "") + EscapeHtml(item.ModalityLabel) + "</span>" +
    '<span class="compact-tasks">🎯 ' + EscapeHtml(taskText) + "</span>" +
    '<span class="compact-end"><span class="compact-host">🔗 ' + EscapeHtml(item.SourceHost) + "</span>" +
    (item.AvailabilityNote ? '<span class="compact-flag" title="' + EscapeHtml(item.AvailabilityNote) + '">⚠️ No longer available</span>' : "") +
    "</span></a>";
}

// Render the A–Z index: the page slice grouped under first-letter headings.
function RenderIndexList(filtered) {
  // Resolve the list container.
  const list = document.getElementById("CompactList");
  if (!list) {
    return;
  }
  // Group the page slice by the catalog name's first letter.
  const page = ComputePage(filtered);
  const showIcons = AppSettings.ShowEmojiIcons !== false;
  const query = AppSettings.HighlightMatches !== false ? AppState.Query : "";
  const groups = new Map();
  for (const item of page) {
    const letter = (item.CatalogName || "?").trim().charAt(0).toUpperCase();
    if (!groups.has(letter)) {
      groups.set(letter, []);
    }
    groups.get(letter).push(item);
  }
  // Render every letter as a heading plus its own compact rows.
  list.innerHTML = Array.from(groups.entries()).sort((a, b) => (a[0] < b[0] ? -1 : 1)).map(([letter, items]) =>
    '<section class="card-group"><h4 class="card-group-title">' + EscapeHtml(letter) + ' <span class="card-group-count num">' + items.length + (items.length === 1 ? " dataset" : " datasets") + "</span></h4>" +
    '<div class="compact-list">' + items.map((item) => BuildCompactRow(item, showIcons, query)).join("") + "</div></section>"
  ).join("");
  // Show or hide the empty state.
  document.getElementById("EmptyState").hidden = filtered.length > 0;
  // Render the pagination bar.
  RenderPagination(filtered.length);
}

// Render the grouped card grids: the page slice grouped by organ or by task.
function RenderGroupedCards(filtered, mode) {
  // Resolve the grid container.
  const grid = document.getElementById("CardGrid");
  if (!grid) {
    return;
  }
  // Group the page slice by the requested key, keeping the filter's order
  // inside every group and the groups in first-appearance order.
  const page = ComputePage(filtered);
  const groups = new Map();
  for (const item of page) {
    let key;
    let icon;
    if (mode === "organ") {
      key = item.AnatomyLabel || "Other";
      icon = item.AnatomyIcon || "🫀";
    } else if (mode === "host") {
      key = item.SourceHost || "Other hosts";
      icon = "🏢";
    } else {
      key = (item.Tasks && item.Tasks.length ? item.Tasks[0] : "Other tasks");
      icon = "🎯";
    }
    if (!groups.has(key)) {
      groups.set(key, {"icon": icon, "items": []});
    }
    groups.get(key).items.push(item);
  }
  // The host groups read largest-first; the organ and task groups keep the
  // filter's first-appearance order.
  const entries = Array.from(groups.entries());
  if (mode === "host") {
    entries.sort((a, b) => (b[1].items.length - a[1].items.length) || (a[0] < b[0] ? -1 : 1));
  }
  // Render every group as a heading plus its own card grid.
  grid.innerHTML = entries.map(([title, group]) =>
    '<section class="card-group"><h4 class="card-group-title">' + EscapeHtml(group.icon + " " + title) + ' <span class="card-group-count num">' + group.items.length + (group.items.length === 1 ? " dataset" : " datasets") + "</span></h4>" +
    '<div class="card-grid">' + group.items.map((item) => RenderCard(item)).join("") + "</div></section>"
  ).join("");
  // Show or hide the empty state.
  document.getElementById("EmptyState").hidden = filtered.length > 0;
  // Render the pagination bar.
  RenderPagination(filtered.length);
}

// Render the compact list's loading skeleton.
function RenderCompactSkeleton() {
  // Resolve the list container.
  const list = document.getElementById("CompactList");
  if (!list) {
    return;
  }
  // Mount the placeholder rows that match the loaded list's shape.
  list.innerHTML = Array.from({"length": 15}, () => '<div class="skeleton skeleton-compact-row" role="status" aria-label="Loading datasets"></div>').join("");
}

// Format the availability detail: the record's note already leads with the
// redundant "No longer available -" phrase, which the banner's strong line
// replaces, so it is stripped and the remainder is capitalized.
function FormatAvailabilityDetail(note) {
  const stripped = String(note).replace(/^no longer available\s*[—-]\s*/i, "");
  const remainder = (stripped || note).trim();
  return remainder.charAt(0).toUpperCase() + remainder.slice(1);
}

// Render the pagination bar for a result count.
function RenderPagination(totalCount) {
  // Resolve the container.
  const bar = document.getElementById("PaginationBar");
  if (!bar) {
    return;
  }
  // The All page size bypasses the pager.
  if (AppState.PageSize >= 1000 || totalCount <= AppState.PageSize) {
    bar.innerHTML = '<span class="page-info num">' + FormatNumber(totalCount) + " datasets</span>";
    return;
  }
  // Compute the page structure.
  const pageCount = Math.ceil(totalCount / AppState.PageSize);
  const windowStart = Math.max(1, Math.min(AppState.Page - 2, pageCount - 4));
  const windowEnd = Math.min(pageCount, windowStart + 4);
  // Assemble the page buttons.
  const buttons = [];
  buttons.push('<button type="button" class="page-btn" data-page="1"' + (AppState.Page === 1 ? " disabled" : "") + ' aria-label="First page">«</button>');
  buttons.push('<button type="button" class="page-btn" data-page="' + (AppState.Page - 1) + '"' + (AppState.Page === 1 ? " disabled" : "") + ' aria-label="Previous page">‹</button>');
  for (let pageNumber = windowStart; pageNumber <= windowEnd; pageNumber++) {
    buttons.push('<button type="button" class="page-btn' + (pageNumber === AppState.Page ? " is-current" : "") + '" data-page="' + pageNumber + '" aria-label="Page ' + pageNumber + '"' + (pageNumber === AppState.Page ? ' aria-current="page"' : "") + ">" + pageNumber + "</button>");
  }
  buttons.push('<button type="button" class="page-btn" data-page="' + (AppState.Page + 1) + '"' + (AppState.Page === pageCount ? " disabled" : "") + ' aria-label="Next page">›</button>');
  buttons.push('<button type="button" class="page-btn" data-page="' + pageCount + '"' + (AppState.Page === pageCount ? " disabled" : "") + ' aria-label="Last page">»</button>');
  // Mount the pager.
  bar.innerHTML = buttons.join("") + '<span class="page-info num">Page ' + AppState.Page + " of " + pageCount + " · " + FormatNumber(totalCount) + " datasets</span>";
}

// Refresh the toolbar counters, chips, and search field from the current state.
function RefreshToolbar() {
  // Update the search field and its clear button.
  const searchInput = document.getElementById("SearchInput");
  if (searchInput) {
    searchInput.value = AppState.Query;
    document.getElementById("SearchClear").classList.toggle("is-visible", AppState.Query.length > 0);
  }
  // Update the result count chip.
  const filtered = ComputeFiltered();
  const countElement = document.getElementById("ResultCount");
  if (countElement) {
    countElement.innerHTML = "<strong>" + FormatNumber(filtered.length) + "</strong> of " + FormatNumber(AppData.length) + " datasets";
  }
  // Update the active-filter summary.
  const activeFilters = CountActiveFilters();
  const summary = document.getElementById("ActiveFilters");
  if (summary) {
    summary.innerHTML = activeFilters > 0 ? '<span>' + activeFilters + " filter" + (activeFilters === 1 ? "" : "s") + ' active</span> <button type="button" class="mini-btn" id="ClearFiltersInline" title="Clear every active filter">✖ Clear</button>' : "";
  }
  // Refresh the facet chips' pressed states without a full rebuild.
  document.querySelectorAll(".facet-chip").forEach((chip) => {
    const group = chip.getAttribute("data-facet-group");
    const value = chip.getAttribute("data-facet-value");
    const isActive = AppState.Facets[group].includes(value);
    chip.classList.toggle("is-active", isActive);
    chip.setAttribute("aria-pressed", String(isActive));
  });
}

// Refresh the whole results region for the current state.
function RefreshResults() {
  // Compute the filtered set and clamp the page number.
  const filtered = ComputeFiltered();
  const pageCount = AppState.PageSize >= 1000 ? 1 : Math.max(1, Math.ceil(filtered.length / AppState.PageSize));
  if (AppState.Page > pageCount) {
    AppState.Page = pageCount;
  }
  // Render the active layout: the cards, the mini grid, and the two grouped
  // grids share the card grid; the compact list renders its own rows; the
  // table stays the table.
  const grid = document.getElementById("CardGrid");
  const compact = document.getElementById("CompactList");
  const table = document.getElementById("TableContainer");
  grid.classList.toggle("is-mini", AppState.Layout === "mini");
  grid.classList.toggle("is-grouped", AppState.Layout === "organ" || AppState.Layout === "task" || AppState.Layout === "host");
  compact.classList.toggle("is-indexed", AppState.Layout === "az");
  if (AppState.Layout === "cards" || AppState.Layout === "mini") {
    table.hidden = true;
    compact.hidden = true;
    grid.hidden = false;
    RenderCards(filtered);
  } else if (AppState.Layout === "organ" || AppState.Layout === "task" || AppState.Layout === "host") {
    table.hidden = true;
    compact.hidden = true;
    grid.hidden = false;
    RenderGroupedCards(filtered, AppState.Layout);
  } else if (AppState.Layout === "compact") {
    table.hidden = true;
    grid.hidden = true;
    compact.hidden = false;
    RenderCompactList(filtered);
  } else if (AppState.Layout === "az") {
    table.hidden = true;
    grid.hidden = true;
    compact.hidden = false;
    RenderIndexList(filtered);
  } else {
    grid.hidden = true;
    compact.hidden = true;
    table.hidden = false;
    RenderTable(filtered);
  }
  // Update the view toggle buttons and the more-views trigger together.
  document.querySelectorAll(".view-toggle button").forEach((button) => {
    const isActive = button.getAttribute("data-layout") === AppState.Layout;
    button.classList.toggle("is-active", isActive);
    button.setAttribute("aria-pressed", String(isActive));
  });
  SyncViewMenuButton();
  // The Visible-columns control belongs to the table view alone.
  const columnsButton = document.getElementById("ColumnsButton");
  if (columnsButton) {
    columnsButton.hidden = AppState.Layout !== "table";
    if (AppState.Layout !== "table") {
      CloseColumnsMenu();
    }
  }
  // Write the shareable URL state.
  WriteUrlState();
}

/* ============================================================================
   8. The settings dialog (vertical rail, flat search, draft-until-save)
   ========================================================================== */

// The module-level dialog state: the working draft and the last invoker.
let SettingsDraft = null;
let SettingsInvoker = null;

// Open the settings dialog on the requested tab with the search pre-filled.
function OpenSettings(tabId, searchQuery) {
  // Remember the invoker so dismissal restores focus.
  SettingsInvoker = document.activeElement;
  // Clone the live settings into the draft.
  SettingsDraft = {...AppSettings};
  // Resolve the dialog elements.
  const backdrop = document.getElementById("SettingsBackdrop");
  const rail = document.getElementById("SettingsRail");
  const content = document.getElementById("SettingsContent");
  if (!backdrop || !rail || !content) {
    return;
  }
  // Build the rail once.
  rail.innerHTML = SettingsTabs.map((tab) => '<button type="button" class="settings-tab' + (tab.Id === (tabId || "Appearance") ? " is-active" : "") + '" data-tab="' + tab.Id + '"><span aria-hidden="true">' + tab.Icon + "</span> " + EscapeHtml(tab.Name) + '<span class="tab-match-badge" data-tab-matches="' + tab.Id + '" hidden>0</span></button>').join("") +
    '<input type="search" class="settings-search" id="SettingsSearch" placeholder="Search settings…" aria-label="Search settings" autocomplete="off">';
  // Render the requested tab into the content area.
  RenderSettingsTab(tabId || "Appearance", searchQuery || "");
  // Show the dialog.
  backdrop.hidden = false;
  backdrop.setAttribute("aria-hidden", "false");
  // Focus the search field so typing immediately filters.
  const search = document.getElementById("SettingsSearch");
  if (search) {
    search.value = searchQuery || "";
    search.focus();
  }
}

// Close the settings dialog and restore focus to the invoker.
function CloseSettings() {
  // Hide the dialog.
  const backdrop = document.getElementById("SettingsBackdrop");
  if (backdrop) {
    backdrop.hidden = true;
    backdrop.setAttribute("aria-hidden", "true");
  }
  // Restore focus to the invoker so keyboard users are never stranded.
  if (SettingsInvoker && SettingsInvoker.focus) {
    SettingsInvoker.focus();
  }
}

// Render one settings tab's rows into the content area.
function RenderSettingsTab(tabId, searchQuery) {
  // Resolve the content container.
  const content = document.getElementById("SettingsContent");
  if (!content) {
    return;
  }
  // Mark the active rail tab.
  document.querySelectorAll(".settings-tab").forEach((tab) => tab.classList.toggle("is-active", tab.getAttribute("data-tab") === tabId));
  // The Shortcuts tab renders its static reference table.
  if (tabId === "Shortcuts") {
    content.innerHTML = '<section class="settings-section"><div class="settings-section-title">Keyboard shortcuts</div><table class="shortcuts-table"><thead><tr><th scope="col">Keys</th><th scope="col">Action</th></tr></thead><tbody>' + ShortcutsList.map((entry) => "<tr><td><span class=\"kbd\">" + EscapeHtml(entry.Keys) + "</span></td><td>" + EscapeHtml(entry.Action) + "</td></tr>").join("") + "</tbody></table></section>";
    return;
  }
  // The About tab renders the project card and the storage controls.
  if (tabId === "About") {
    content.innerHTML =
      '<section class="settings-section"><div class="settings-section-title">About this catalog</div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Medical AI Datasets</span><span class="settings-row-hint">' + FormatNumber(AppData.length) + " datasets · " + FormatNumber(ComputeFacetCounts("ModalityLabel").length) + " modalities · " + FormatNumber(ComputeFacetCounts("SourceHost").length) + ' source hosts</span></div></div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Documentation</span><span class="settings-row-hint">The full guide lives on ReadTheDocs.</span></div><div class="settings-row-control"><a class="btn" href="' + SiteMeta.DocsUrl + '" target="_blank" rel="noopener noreferrer">Open the guide</a></div></div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">License</span><span class="settings-row-hint">' + EscapeHtml(SiteMeta.LicenseName) + ' — see the repository for the terms.</span></div><div class="settings-row-control"><a class="btn" href="' + SiteMeta.LicenseUrl + '" target="_blank" rel="noopener noreferrer">Read the license</a></div></div>' +
      "</section>" +
      '<section class="settings-section"><div class="settings-section-title">Settings storage</div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Your settings live in this browser</span><span class="settings-row-hint">Nothing is sent anywhere; the settings persist in local storage on this device only.</span></div><div class="settings-row-control"><span class="stored-locally-hint">💾 Stored locally</span></div></div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Export settings</span><span class="settings-row-hint">Download every preference as a JSON file.</span></div><div class="settings-row-control"><button type="button" class="btn" id="ExportSettingsBtn">Export</button></div></div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Import settings</span><span class="settings-row-hint">Load a previously exported settings file.</span></div><div class="settings-row-control"><button type="button" class="btn" id="ImportSettingsBtn">Import</button><input type="file" id="ImportSettingsFile" accept="application/json,.json" hidden></div></div>' +
      '<div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Reset settings</span><span class="settings-row-hint">Restore every preference to its default value.</span></div><div class="settings-row-control"><button type="button" class="btn btn-danger" id="ResetSettingsBtn">Reset</button></div></div>' +
      "</section>";
    // Wire the storage action buttons.
    WireAboutTabActions();
    return;
  }
  // Group the schema rows for the requested tab.
  const rows = SettingsSchema.filter((row) => row.Tab === tabId);
  // Filter the rows when a search query is present.
  const visibleRows = searchQuery ? rows.filter((row) => SettingsRowMatches(row, searchQuery)) : rows;
  // Render the tab header and its rows.
  const sections = [];
  if (tabId === "Accessibility") {
    // The accessibility tab opens with its honest-limits note.
    sections.push('<div class="settings-intro"><div class="settings-row-label"><span class="settings-row-name">These switches stack freely</span><span class="settings-row-hint">Every switch applies immediately after saving, persists across visits, and combines with the others. The suite\'s limits are documented in the KNOWN-ISSUES page of the repository.</span></div></div>');
  }
  // Render the theme swatch grid once at the top of the Appearance tab.
  if (tabId === "Appearance") {
    const swatches = ThemeRegistry.map((theme) => '<button type="button" class="theme-swatch' + (SettingsDraft.Theme === theme.Id ? " is-active" : "") + '" data-theme-choice="' + theme.Id + '" title="Use the ' + EscapeHtml(theme.Name) + ' theme" aria-pressed="' + (SettingsDraft.Theme === theme.Id) + '"><span class="theme-swatch-preview" data-swatch="' + theme.Swatch + '"></span><span class="theme-swatch-name">' + EscapeHtml(theme.Name) + "</span></button>").join("");
    sections.push('<section class="settings-section"><div class="settings-row"><div class="settings-row-label"><span class="settings-row-name">Interface theme</span><span class="settings-row-hint">One registry drives the picker, the quick menu, and the generated pages.</span></div><div class="settings-row-control"><button type="button" class="btn" data-theme-choice="system" aria-pressed="' + (SettingsDraft.Theme === "system") + '">🖥️ Follow system</button></div></div><div class="theme-swatches">' + swatches + "</div></section>");
  }
  // Render the shared rows for the tab (skipping the theme row, which the swatch grid owns).
  const rowControls = visibleRows.filter((row) => row.Control !== "theme").map((row) => RenderSettingsRow(row)).join("");
  const sectionTitles = {
    "Appearance": "🎨 General appearance",
    "Accessibility": "♿ The accessibility switches",
    "Table and Data": "🗂️ Table and data",
    "Behavior": "⚙️ Behavior"
  };
  const sectionTitle = (visibleRows.length > 0 && !searchQuery) ? '<div class="settings-section-title">' + sectionTitles[tabId] + "</div>" : "";
  sections.push('<section class="settings-section">' + sectionTitle + rowControls + "</section>");
  // Mount the tab content.
  content.innerHTML = sections.join("");
  // Wire the interactive controls of the freshly rendered rows.
  WireSettingsRows();
}

// Check whether a settings row matches the flat search query.
function SettingsRowMatches(row, query) {
  // Match against the row's name, hint, tab, and option labels.
  const haystack = [row.Name, row.Hint, row.Tab].concat((row.Options || []).map((option) => option.Label)).join(" ").toLowerCase();
  // Every space-separated term must appear.
  return query.toLowerCase().split(/\s+/).filter(Boolean).every((term) => haystack.includes(term));
}

// Render one settings row through the shared row primitive.
function RenderSettingsRow(row) {
  // Compose the control for the row's shape.
  let control = "";
  if (row.Control === "switch") {
    // The switch control with its accessible input.
    control = '<label class="switch"><input type="checkbox" data-setting="' + row.Id + '" aria-label="' + EscapeHtml(row.Name) + '" aria-describedby="' + row.Id + '-hint"' + (SettingsDraft[row.Id] === true ? " checked" : "") + '><span class="switch-track"></span><span class="switch-thumb"></span></label>';
  } else if (row.Control === "select") {
    // The select control with its options.
    control = '<select class="select-control" data-setting="' + row.Id + '" aria-label="' + EscapeHtml(row.Name) + '">' + row.Options.map((option) => '<option value="' + EscapeHtml(option.Value) + '"' + (String(SettingsDraft[row.Id]) === String(option.Value) ? " selected" : "") + ">" + EscapeHtml(option.Label) + "</option>").join("") + "</select>";
  }
  // Assemble the shared row shape.
  return '<div class="settings-row" data-row-id="' + row.Id + '"><div class="settings-row-label"><span class="settings-row-name">' + EscapeHtml(row.Name) + '</span><span class="settings-row-hint" id="' + row.Id + '-hint">' + EscapeHtml(row.Hint) + "</span></div><div class=\"settings-row-control\">" + control + "</div></div>";
}

// Wire the freshly rendered settings rows and swatches.
function WireSettingsRows() {
  // Apply the theme swatch preview colors through the CSS object model (the CSP blocks inline style attributes).
  document.querySelectorAll("#SettingsContent [data-swatch]").forEach((element) => {
    element.style.background = element.getAttribute("data-swatch");
  });
  // Wire every switch and select to the draft.
  document.querySelectorAll("#SettingsContent [data-setting]").forEach((control) => {
    const handler = () => {
      // Write the control's value into the draft.
      const key = control.getAttribute("data-setting");
      SettingsDraft[key] = control.type === "checkbox" ? control.checked : control.value;
      // Surface the dirty state.
      MarkSettingsDirty();
    };
    // Bind the event the control's shape uses.
    control.addEventListener(control.type === "checkbox" ? "change" : "change", handler);
  });
  // Wire the theme swatch choices.
  document.querySelectorAll("#SettingsContent [data-theme-choice]").forEach((button) => {
    button.addEventListener("click", () => {
      // Write the choice into the draft and refresh the pressed states.
      SettingsDraft.Theme = button.getAttribute("data-theme-choice");
      document.querySelectorAll("#SettingsContent [data-theme-choice]").forEach((other) => {
        const isActive = other.getAttribute("data-theme-choice") === SettingsDraft.Theme;
        other.classList.toggle("is-active", other.classList.contains("theme-swatch") && isActive);
        other.setAttribute("aria-pressed", String(isActive));
      });
      // Surface the dirty state.
      MarkSettingsDirty();
    });
  });
}

// Wire the About tab's storage action buttons.
function WireAboutTabActions() {
  // The export button downloads the settings file.
  const exportButton = document.getElementById("ExportSettingsBtn");
  if (exportButton) {
    exportButton.addEventListener("click", () => {
      DownloadJsonFile("medical-datasets-settings.json", AppSettings);
      ShowToast("Settings exported.");
    });
  }
  // The import button opens the file picker.
  const importButton = document.getElementById("ImportSettingsBtn");
  const importFile = document.getElementById("ImportSettingsFile");
  if (importButton && importFile) {
    importButton.addEventListener("click", () => importFile.click());
    importFile.addEventListener("change", () => {
      // Read the chosen file and merge its known keys.
      const file = importFile.files && importFile.files[0];
      if (!file) {
        return;
      }
      const reader = new FileReader();
      reader.onload = () => {
        try {
          // Parse and validate the payload.
          const parsed = JSON.parse(String(reader.result));
          const accepted = {};
          for (const row of SettingsSchema) {
            if (row.Id in parsed) {
              accepted[row.Id] = parsed[row.Id];
            }
          }
          if (Object.keys(accepted).length === 0) {
            ShowToast("The file carries no known settings.", true);
            return;
          }
          // Apply and persist the imported settings.
          AppSettings = {...AppSettings, ...accepted};
          SaveSettings(AppSettings);
          ApplySettingsToDocument(AppSettings);
          // Re-open the About tab so the page reflects the new state.
          OpenSettings("About");
          ShowToast("Settings imported.");
        } catch (error) {
          ShowToast("The settings file could not be read.", true);
        }
      };
      reader.readAsText(file);
    });
  }
  // The reset button restores the schema defaults.
  const resetButton = document.getElementById("ResetSettingsBtn");
  if (resetButton) {
    resetButton.addEventListener("click", () => {
      // Confirm the destructive reset.
      if (!window.confirm("Reset every preference to its default value?")) {
        return;
      }
      // Rebuild the defaults from the schema.
      const defaults = {};
      for (const row of SettingsSchema) {
        defaults[row.Id] = row.Default;
      }
      AppSettings = defaults;
      SaveSettings(AppSettings);
      ApplySettingsToDocument(AppSettings);
      // Re-open the About tab on the reset state.
      OpenSettings("About");
      ShowToast("Settings reset to defaults.");
    });
  }
}

// Surface the draft's dirty state on the footer.
function MarkSettingsDirty() {
  // Compare the draft against the live settings.
  const dirty = SettingsSchema.some((row) => String(SettingsDraft[row.Id]) !== String(AppSettings[row.Id]));
  // Toggle the footer notice.
  const hint = document.getElementById("SettingsDirtyHint");
  if (hint) {
    hint.classList.toggle("is-visible", dirty);
  }
}

// Run the flat settings search: switch to the matching tab, scroll to the row, ring-highlight it.
function RunSettingsSearch(query) {
  // Update every tab's match badge count.
  const badges = document.querySelectorAll("[data-tab-matches]");
  badges.forEach((badge) => badge.setAttribute("hidden", "hidden"));
  // An empty query keeps the current tab clean.
  if (!query.trim()) {
    return;
  }
  // Find the first row that matches across every tab.
  for (const tab of SettingsTabs) {
    const rows = SettingsSchema.filter((row) => row.Tab === tab.Id && SettingsRowMatches(row, query));
    if (rows.length > 0) {
      // Switch to the tab that owns the first match.
      RenderSettingsTab(tab.Id, query);
      // Update the badges for every tab.
      UpdateSettingsTabBadges(query);
      // Scroll to the first matching row and ring-highlight it.
      const row = document.querySelector("#SettingsContent .settings-row[data-row-id]");
      if (row) {
        row.scrollIntoView({"block": "center", "behavior": "smooth"});
        row.classList.add("is-highlighted");
        setTimeout(() => row.classList.remove("is-highlighted"), 1800);
      }
      return;
    }
  }
  // No match anywhere: keep the current tab rendered.
  UpdateSettingsTabBadges(query);
}

// Update the per-tab match badges for the current search.
function UpdateSettingsTabBadges(query) {
  // Bail out on an empty query.
  if (!query.trim()) {
    return;
  }
  // Count the matching rows per tab and surface the badge.
  for (const tab of SettingsTabs) {
    const count = SettingsSchema.filter((row) => row.Tab === tab.Id && SettingsRowMatches(row, query)).length;
    const badge = document.querySelector('[data-tab-matches="' + tab.Id + '"]');
    if (badge && count > 0) {
      badge.textContent = String(count);
      badge.removeAttribute("hidden");
    }
  }
}

// Apply the settings draft and close the dialog.
// Keep the facet sidebar's sticky offset below the sticky toolbar, whose
// height changes with the viewport, the text scale, and the theme. The offset
// is the header's bottom plus the toolbar's height (its flow position moves
// with the page; its height is what the sticky stack actually occupies).
function UpdateFacetOffset() {
  const header = document.querySelector(".site-header");
  const toolbar = document.querySelector(".toolbar");
  if (!header || !toolbar) {
    return;
  }
  const offset = Math.round(header.getBoundingClientRect().bottom + toolbar.getBoundingClientRect().height) + 6;
  document.documentElement.style.setProperty("--FacetStickyTop", offset + "px");
  document.documentElement.style.setProperty("--FacetStickyMax", "calc(100vh - " + (offset + 16) + "px)");
}

function ApplySettingsDraft() {
  // Persist the draft as the live settings.
  AppSettings = {...SettingsDraft};
  SaveSettings(AppSettings);
  ApplySettingsToDocument(AppSettings);
  // Refresh the surfaces that read the settings.
  RefreshResults();
  // The text scale and density settings can change the toolbar's height.
  UpdateFacetOffset();
  ShowToast("Settings saved.");
  CloseSettings();
}

/* ============================================================================
   9. The dataset detail modal
   ========================================================================== */

// The element that opened the detail modal, for focus restoration.
let DetailInvoker = null;

// Open the dataset detail modal for a slug.
function OpenDetailModal(slug) {
  // Resolve the record for the slug.
  const item = AppData.find((record) => record.Slug === slug);
  if (!item) {
    ShowToast("That dataset could not be found.", true);
    return;
  }
  // Remember the invoker for the focus restoration.
  DetailInvoker = document.activeElement;
  // Resolve the modal elements.
  const backdrop = document.getElementById("DetailBackdrop");
  const title = document.getElementById("DetailTitle");
  const body = document.getElementById("DetailBody");
  if (!backdrop || !title || !body) {
    return;
  }
  // Compose the metadata rows shown in the modal.
  const metaRows = [
    ["Target anatomy", item.AnatomyTitle || item.AnatomyLabel],
    ["Imaging modality", item.ModalityTitle || item.ModalityLabel],
    ["Supported tasks", (item.Tasks || []).join(", ")],
    ["Class structure", item.Classes || item.ClassType],
    ["Total images or records", item.TotalImages],
    ["Total size", item.TotalSize],
    ["Image size", item.ImageSize],
    ["Data format", item.DataFormat],
    ["Train / test split", item.TrainTestSplit],
    ["Demographics", item.Demographics],
    ["Last accessed", item.LastAccessed],
    ["Availability", item.AvailabilityNote],
    ["Source note", item.SourceNote]
  ];
  // Render the metadata table with only the rows that carry values.
  const metaTable = '<table class="meta-table"><tbody>' + metaRows.filter((row) => row[1]).map((row) => "<tr><th scope=\"row\">" + row[0] + "</th><td>" + EscapeHtml(row[1]) + "</td></tr>").join("") + "</tbody></table>";
  // Compose the study line when the record carries one.
  const studyLine = item.Study ? '<p class="page-study">' + EscapeHtml(item.Study) + "</p>" : "";
  // Compose the availability banner when the record carries a source-status
  // note: the strong lead on its own line, the verification detail beneath.
  const availabilityNotice = item.AvailabilityNote ? '<div class="availability-notice" role="note"><span class="page-notice-icon" aria-hidden="true">⚠️</span><div class="page-notice-body"><strong class="page-notice-title">Source no longer available</strong><span class="page-notice-detail">' + EscapeHtml(FormatAvailabilityDetail(item.AvailabilityNote)) + (/[.!?]$/.test(FormatAvailabilityDetail(item.AvailabilityNote)) ? "" : ".") + " The entry is kept for reference and research provenance.</span></div></div>" : "";
  // Compose the citation block with its copy affordance.
  const citationBlock = item.Bibtex ? '<div class="settings-section-title citation-title">Citation (BibTeX)</div><pre class="citation-block" id="DetailBibtex">' + EscapeHtml(item.Bibtex) + "</pre>" : "";
  // Mount the modal content.
  title.textContent = (item.CatalogIcon ? item.CatalogIcon + " " : "") + item.CatalogName;
  body.innerHTML = studyLine + availabilityNotice + metaTable + citationBlock;
  // Compose the footer actions.
  const footer = document.getElementById("DetailFooter");
  const target = AppSettings.OpenInNewTab !== false ? ' target="_blank" rel="noopener noreferrer"' : "";
  footer.innerHTML =
    '<a class="btn btn-primary" href="Datasets/' + encodeURIComponent(item.Slug) + '.html"' + target + '>📄 Open the full page</a>' +
    '<a class="btn" href="' + EscapeHtml(item.SourceUrl) + '"' + target + '>🔗 Source (' + EscapeHtml(item.SourceHost) + ")</a>" +
    '<button type="button" class="btn" id="DetailCopyUrl" data-url="' + EscapeHtml(item.SourceUrl) + '">📋 Copy source link</button>' +
    (item.Bibtex ? '<button type="button" class="btn" id="DetailCopyBibtex">📚 Copy BibTeX</button>' : "");
  // Wire the footer's copy actions.
  document.getElementById("DetailCopyUrl").addEventListener("click", (event) => CopyToClipboard(event.currentTarget.getAttribute("data-url"), "Source link copied."));
  const copyBibtex = document.getElementById("DetailCopyBibtex");
  if (copyBibtex) {
    copyBibtex.addEventListener("click", () => CopyToClipboard(item.Bibtex, "BibTeX citation copied."));
  }
  // Show the modal and move focus into it.
  backdrop.hidden = false;
  backdrop.setAttribute("aria-hidden", "false");
  document.getElementById("DetailClose").focus();
  // Record the focused dataset in the URL state.
  AppState.FocusedDataset = slug;
  WriteUrlState();
}

// Open the support QR viewer (the footer thumb and the About view share it).
function OpenSupportQr() {
  // Reveal the backdrop.
  const backdrop = document.getElementById("SupportQrBackdrop");
  if (backdrop) {
    backdrop.hidden = false;
    backdrop.setAttribute("aria-hidden", "false");
  }
  // Move the focus to the close affordance so keyboard readers land inside.
  const close = document.getElementById("SupportQrClose");
  if (close) {
    close.focus();
  }
}

// Close the support QR viewer.
function CloseSupportQr() {
  // Hide the backdrop.
  const backdrop = document.getElementById("SupportQrBackdrop");
  if (backdrop) {
    backdrop.hidden = true;
    backdrop.setAttribute("aria-hidden", "true");
  }
}

// Close the dataset detail modal.
function CloseDetailModal() {
  // Hide the modal.
  const backdrop = document.getElementById("DetailBackdrop");
  if (backdrop) {
    backdrop.hidden = true;
    backdrop.setAttribute("aria-hidden", "true");
  }
  // Restore the focus to the invoker.
  if (DetailInvoker && DetailInvoker.focus) {
    DetailInvoker.focus();
  }
  // Drop the focused dataset from the URL state.
  AppState.FocusedDataset = null;
  WriteUrlState();
}

/* ============================================================================
   10. The command palette
   ========================================================================== */

// The palette's module-level state.
let PaletteInvoker = null;
let PaletteSelection = 0;
let PaletteItems = [];

// Open the command palette.
function OpenPalette() {
  // Remember the invoker for the focus restoration.
  PaletteInvoker = document.activeElement;
  // Resolve the palette elements.
  const backdrop = document.getElementById("PaletteBackdrop");
  const input = document.getElementById("PaletteInput");
  if (!backdrop || !input) {
    return;
  }
  // Show the palette and focus its input.
  backdrop.hidden = false;
  backdrop.setAttribute("aria-hidden", "false");
  input.value = "";
  // Render the initial result set.
  RenderPalette("");
  input.focus();
}

// Close the command palette.
function ClosePalette() {
  // Hide the palette.
  const backdrop = document.getElementById("PaletteBackdrop");
  if (backdrop) {
    backdrop.hidden = true;
    backdrop.setAttribute("aria-hidden", "true");
  }
  // Restore the focus to the invoker.
  if (PaletteInvoker && PaletteInvoker.focus) {
    PaletteInvoker.focus();
  }
}

// Build the palette's action catalog.
function BuildPaletteActions() {
  // The fixed action list with its group, icon, label, hint, and executor.
  return [
    {
      "Group": "Actions",
      "Icon": "⚙️",
      "Label": "Open settings",
      "Hint": "Appearance, accessibility, data",
      "Run": () => OpenSettings()
    },
    {
      "Group": "Actions",
      "Icon": "🌗",
      "Label": "Toggle light and dark themes",
      "Hint": "Quick switch",
      "Run": () => QuickToggleTheme()
    },
    {
      "Group": "Actions", "Icon": "🗂️", "Label": "Switch to table view", "Hint": "Layout", "Run": () => {
        AppState.Layout = "table";
        RefreshResults();
      }
    },
    {
      "Group": "Actions", "Icon": "🃏", "Label": "Switch to card view", "Hint": "Layout", "Run": () => {
        AppState.Layout = "cards";
        RefreshResults();
      }
    },
    {
      "Group": "Actions",
      "Icon": "🧹",
      "Label": "Clear all filters",
      "Hint": "Reset",
      "Run": () => ClearAllFilters(false)
    },
    {
      "Group": "Actions",
      "Icon": "⬇️",
      "Label": "Export the filtered catalog as CSV",
      "Hint": "Export",
      "Run": () => ExportCsv()
    },
    {
      "Group": "Actions",
      "Icon": "⬇️",
      "Label": "Export the filtered catalog as JSON",
      "Hint": "Export",
      "Run": () => ExportJson()
    },
    {
      "Group": "Actions",
      "Icon": "🔗",
      "Label": "Copy a share link to the current view",
      "Hint": "Share",
      "Run": () => CopyToClipboard(location.href, "Share link copied.")
    },
    {"Group": "Actions", "Icon": "🖨️", "Label": "Print the catalog", "Hint": "Print", "Run": () => window.print()},
    {
      "Group": "Navigation",
      "Icon": "📚",
      "Label": "Open the documentation guide",
      "Hint": "ReadTheDocs",
      "Run": () => window.open(SiteMeta.DocsUrl, "_blank", "noopener")
    },
    {
      "Group": "Navigation",
      "Icon": "🐙",
      "Label": "Open the GitHub repository",
      "Hint": "Source",
      "Run": () => window.open(SiteMeta.RepositoryUrl, "_blank", "noopener")
    },
    {
      "Group": "Navigation",
      "Icon": "👤",
      "Label": "Open the author website",
      "Hint": "Hossam Magdy Balaha",
      "Run": () => window.open(SiteMeta.AuthorUrl, "_blank", "noopener")
    },
    {
      "Group": "Navigation",
      "Icon": "☕",
      "Label": "Support the project",
      "Hint": "Buy a coffee",
      "Run": () => window.open(SiteMeta.FundingUrl, "_blank", "noopener")
    },
    {
      "Group": "Navigation",
      "Icon": "ℹ️",
      "Label": "Open the about view",
      "Hint": "Author and projects",
      "Run": () => SwitchView("about")
    },
    {
      "Group": "Navigation",
      "Icon": "🗂️",
      "Label": "Back to the catalog",
      "Hint": "Datasets",
      "Run": () => SwitchView("catalog")
    }
  ];
}

// Render the palette results for a query.
function RenderPalette(query) {
  // Resolve the results container.
  const results = document.getElementById("PaletteResults");
  if (!results) {
    return;
  }
  // Score the datasets against the query.
  const datasetMatches = AppData.map((item) => ({
    "Item": item,
    "Score": FuzzyScore(query, item.CatalogName)
  })).filter((entry) => entry.Score > 0).sort((a, b) => b.Score - a.Score).slice(0, 7).map((entry) => ({
    "Group": "Datasets",
    "Icon": entry.Item.CatalogIcon || "🗂️",
    "Label": entry.Item.CatalogName,
    "Hint": entry.Item.ModalityLabel,
    "Run": () => OpenDetailModal(entry.Item.Slug)
  }));
  // Score the actions and navigation commands.
  const commandPool = BuildPaletteActions();
  const commandMatches = commandPool.map((action) => ({
    "Action": action,
    "Score": FuzzyScore(query, action.Label)
  })).filter((entry) => entry.Score > 0).sort((a, b) => b.Score - a.Score).map((entry) => entry.Action);
  // Prepend the recent commands when no query is typed.
  let recentMatches = [];
  if (!query) {
    const recents = LoadPaletteRecents();
    recentMatches = commandPool.filter((action) => recents.includes(action.Label));
  }
  // Assemble the visible items: recent first, then datasets, then commands.
  PaletteItems = [...recentMatches, ...datasetMatches, ...commandMatches];
  // Reset the selection to the first item.
  PaletteSelection = 0;
  // Group the items for the render.
  const groups = [];
  if (recentMatches.length > 0) {
    groups.push({"Title": "Recent", "Items": recentMatches});
  }
  if (datasetMatches.length > 0) {
    groups.push({"Title": "Datasets", "Items": datasetMatches});
  }
  if (commandMatches.length > 0) {
    groups.push({"Title": "Commands", "Items": commandMatches});
  }
  // Compose the empty state when nothing matched.
  if (groups.length === 0) {
    results.innerHTML = '<div class="empty-state palette-empty"><span class="empty-icon">🔍</span><span class="empty-title">No matches</span><span class="empty-description">No command or dataset matches that query.</span></div>';
    return;
  }
  // Render the grouped list with its selection markers.
  let flatIndex = 0;
  results.innerHTML = groups.map((group) => '<div class="palette-group-title">' + EscapeHtml(group.Title) + "</div>" + group.Items.map((item) => {
    const isSelected = flatIndex === PaletteSelection;
    const html = '<div class="palette-item' + (isSelected ? " is-selected" : "") + '" role="option" aria-selected="' + isSelected + '" tabindex="-1" data-palette-index="' + flatIndex + '"><span class="palette-item-icon" aria-hidden="true">' + EscapeHtml(item.Icon) + '</span><span class="palette-item-label">' + HighlightText(EscapeHtml(item.Label), query) + '</span><span class="palette-item-hint">' + EscapeHtml(item.Hint || "") + "</span></div>";
    flatIndex += 1;
    return html;
  }).join("")).join("");
}

// Read the persisted recent palette commands.
function LoadPaletteRecents() {
  // Read and parse the recents list.
  try {
    const raw = localStorage.getItem(StorageKeys.Recents);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch (error) {
    return [];
  }
}

// Record an executed command label in the recents list.
function RememberPaletteRecent(label) {
  // Read, prepend, deduplicate, cap, and persist the recents.
  const recents = LoadPaletteRecents().filter((entry) => entry !== label);
  recents.unshift(label);
  // Persist the list, degrading to the in-memory list when the store is blocked.
  try {
    localStorage.setItem(StorageKeys.Recents, JSON.stringify(recents.slice(0, 6)));
  } catch (error) {
    // The recents apply for this visit only.
  }
}

// Execute the palette item at an index.
function ExecutePaletteItem(index) {
  // Resolve the item and bail out when it is missing.
  const item = PaletteItems[index];
  if (!item) {
    return;
  }
  // Remember the executed label when it is a command.
  if (item.Group !== "Datasets") {
    RememberPaletteRecent(item.Label);
  }
  // Close the palette before running the command.
  ClosePalette();
  // Run the command.
  item.Run();
}

// Move the palette selection by a delta with wraparound.
function MovePaletteSelection(delta) {
  // Bail out when there is nothing to select.
  if (PaletteItems.length === 0) {
    return;
  }
  // Advance the selection with wraparound.
  PaletteSelection = (PaletteSelection + delta + PaletteItems.length) % PaletteItems.length;
  // Refresh the selection markers.
  document.querySelectorAll(".palette-item").forEach((element) => {
    const isSelected = Number(element.getAttribute("data-palette-index")) === PaletteSelection;
    element.classList.toggle("is-selected", isSelected);
    element.setAttribute("aria-selected", String(isSelected));
  });
  // Scroll the selected item into view.
  const selected = document.querySelector('.palette-item[data-palette-index="' + PaletteSelection + '"]');
  if (selected) {
    selected.scrollIntoView({"block": "nearest"});
  }
}

// The quick theme toggle lives in Shared.js so every surface shares one engine.

/* ============================================================================
   11. The export utilities
   ========================================================================== */

// Build the export row objects for the current filtered set.
function BuildExportRows() {
  // Map the filtered and sorted records into the flat export shape.
  return SortRecords(ComputeFiltered(), AppState.Sort).map((item) => ({
    "Dataset": item.CatalogName,
    "Anatomy": item.AnatomyLabel,
    "Modality": item.ModalityLabel,
    "Tasks": (item.Tasks || []).join("; "),
    "ClassStructure": item.Classes,
    "ClassType": item.ClassType,
    "LastAccessed": item.LastAccessed,
    "SourceUrl": item.SourceUrl,
    "SourceHost": item.SourceHost,
    "DetailsPage": new URL("Datasets/" + encodeURIComponent(item.Slug) + ".html", location.href).href
  }));
}

// Export the filtered catalog as a CSV file.
function ExportCsv() {
  // Resolve the export rows and the header order.
  const rows = BuildExportRows();
  if (rows.length === 0) {
    ShowToast("Nothing to export — the current filter matches no datasets.", true);
    return;
  }
  const headers = Object.keys(rows[0]);
  // Compose the CSV with every field quoted and doubled quotes escaped.
  const lines = [headers.join(",")];
  for (const row of rows) {
    lines.push(headers.map((header) => '"' + String(row[header] == null ? "" : row[header]).replace(/"/g, '""') + '"').join(","));
  }
  // Download the CSV file.
  DownloadTextFile("medical-ai-datasets.csv", "\ufeff" + lines.join("\r\n"), "text/csv");
  ShowToast("CSV exported (" + rows.length + " datasets).");
}

// Export the filtered catalog as a JSON file.
function ExportJson() {
  // Resolve the export rows.
  const rows = BuildExportRows();
  if (rows.length === 0) {
    ShowToast("Nothing to export — the current filter matches no datasets.", true);
    return;
  }
  // Download the JSON file with its metadata envelope.
  DownloadJsonFile("medical-ai-datasets.json", {
    "Catalog": "Medical AI Datasets",
    "ExportedAt": new Date().toISOString(),
    "Count": rows.length,
    "Datasets": rows
  });
  ShowToast("JSON exported (" + rows.length + " datasets).");
}

// Export the filtered catalog as a Markdown table.
function ExportMarkdown() {
  // Resolve the export rows and the header order.
  const rows = BuildExportRows();
  if (rows.length === 0) {
    ShowToast("Nothing to export — the current filter matches no datasets.", true);
    return;
  }
  const headers = ["Dataset", "Anatomy", "Modality", "Tasks", "Class Structure", "Last Accessed", "Source"];
  // Compose the Markdown table.
  const lines = ["| " + headers.join(" | ") + " |", "| " + headers.map(() => "---").join(" | ") + " |"];
  for (const row of rows) {
    lines.push("| " + [row.Dataset, row.Anatomy, row.Modality, row.Tasks, row.ClassStructure, row.LastAccessed, row.SourceUrl].map((cell) => String(cell == null ? "" : cell).replace(/\|/g, "\\|")).join(" | ") + " |");
  }
  // Download the Markdown file.
  DownloadTextFile("medical-ai-datasets.md", lines.join("\n"), "text/markdown");
  ShowToast("Markdown exported (" + rows.length + " datasets).");
}

/* ============================================================================
   12. The view switching (catalog and about)
   ========================================================================== */

// Switch the primary view between the catalog and the about page.
function SwitchView(viewId) {
  // Update the state and the nav markers.
  AppState.View = viewId;
  document.querySelectorAll(".main-nav a[data-nav]").forEach((link) => link.classList.toggle("is-active", link.getAttribute("data-nav") === viewId));
  // Resolve the view containers.
  const catalogView = document.getElementById("CatalogView");
  const aboutView = document.getElementById("AboutView");
  // Show the skeleton for the view switch with the 300 ms minimum hold.
  if (viewId === "about") {
    catalogView.hidden = true;
    aboutView.hidden = false;
    // Show the skeleton while the about view renders from its data.
    const skeletonLayer = document.getElementById("AboutSkeleton");
    const contentLayer = document.getElementById("AboutContent");
    skeletonLayer.hidden = false;
    contentLayer.hidden = true;
    setTimeout(() => {
      // Render the about view from the featured projects and author constants.
      RenderAboutView();
      // Fade the skeleton out and the content in.
      skeletonLayer.hidden = true;
      contentLayer.hidden = false;
    }, 320);
  } else {
    aboutView.hidden = true;
    catalogView.hidden = false;
    // Refresh the results so the counts reflect any state changes.
    RefreshResults();
  }
}

// Render the about view's author card and featured projects table.
function RenderAboutView() {
  // Resolve the content container.
  const content = document.getElementById("AboutContent");
  if (!content) {
    return;
  }
  // Compose the author card (the prose; the channels live in the contact card).
  const authorCard =
    '<section class="about-card"><h2>👤 About the author</h2>' +
    "<p>" + EscapeHtml(SiteMeta.AuthorName) + " is a Ph.D. candidate and graduate teaching assistant in the Bioengineering Department at the University of Louisville, and an assistant lecturer in the Computer Engineering and Control Systems Department at Mansoura University. His research covers medical image analysis, deep learning, and computer vision, with 50+ journal papers, a U.S. patent, and best-student-paper recognition at ICPR 2024.</p>" +
    "<p>Degrees, appointments, publications, and citation metrics change over time — the up-to-date CV is always at <a href=\"" + SiteMeta.AuthorUrl + "\" target=\"_blank\" rel=\"noopener noreferrer\">hossambalaha.github.io</a>.</p></section>";
  // Compose the contact card: one row per channel.
  const contactChannels = [
    {"Icon": "🌐", "Label": "Website / CV", "Url": SiteMeta.AuthorUrl, "Value": "hossambalaha.github.io"},
    {"Icon": "📧", "Label": "Email", "Url": "mailto:h3ossam@gmail.com", "Value": "h3ossam@gmail.com"},
    {"Icon": "🐙", "Label": "GitHub", "Url": "https://github.com/HossamBalaha", "Value": "github.com/HossamBalaha"},
    {
      "Icon": "🎓",
      "Label": "Google Scholar",
      "Url": "https://scholar.google.com/citations?user=S_EDE0QAAAAJ&hl=en",
      "Value": "scholar.google.com"
    },
    {
      "Icon": "🆔",
      "Label": "ORCID",
      "Url": "https://orcid.org/0000-0002-0686-4411",
      "Value": "orcid.org/0000-0002-0686-4411"
    },
    {
      "Icon": "🧪",
      "Label": "ResearchGate",
      "Url": "https://www.researchgate.net/profile/Hossam_Balaha2",
      "Value": "researchgate.net/profile/Hossam_Balaha2"
    },
    {
      "Icon": "💼",
      "Label": "LinkedIn",
      "Url": "https://www.linkedin.com/in/hossam-magdy-balaha",
      "Value": "linkedin.com/in/hossam-magdy-balaha"
    }
  ];
  const contactCard =
    '<section class="about-card"><h2>📬 Contact</h2>' +
    "<p>Questions, corrections, licensing discussions, and collaboration proposals all reach the maintainer through the channels below.</p>" +
    '<div class="contact-list">' + contactChannels.map((channel) =>
      '<div class="contact-row"><span class="contact-row-label">' + channel.Icon + " " + EscapeHtml(channel.Label) + '</span><a class="contact-row-link" href="' + channel.Url + '" target="_blank" rel="noopener noreferrer">' + EscapeHtml(channel.Value) + "</a></div>"
    ).join("") + "</div></section>";
  // Compose the featured projects table.
  const projectsTable =
    '<section class="about-card"><h2>🚀 Featured projects</h2>' +
    '<p>Companion research tools and applications from the same author, promoted from the portfolio at <a href="' + SiteMeta.AuthorUrl + '" target="_blank" rel="noopener noreferrer">hossambalaha.github.io</a>.</p>' +
    '<div class="table-scroll-wrap"><table class="featured-table"><thead><tr><th scope="col">Project</th><th scope="col">What it does</th></tr></thead><tbody>' +
    FeaturedProjects.map((project) => "<tr><td><a href=\"" + project.Url + '" target="_blank" rel="noopener noreferrer">' + EscapeHtml(project.Name) + "</a></td><td>" + EscapeHtml(project.Pitch) + "</td></tr>").join("") +
    "</tbody></table></div></section>";
  // Compose the support card with the scannable QR thumb.
  const supportCard =
    '<section class="about-card"><h2>☕ Support this project</h2>' +
    "<p>This catalog is maintained as free, open research metadata — it is free and stays free. If it saved you time, you can say thanks through Buy Me A Coffee; every coffee funds more curated datasets and tools.</p>" +
    '<div class="support-card-row"><div class="page-actions"><a class="btn btn-primary" href="' + SiteMeta.FundingUrl + '" target="_blank" rel="noopener noreferrer">☕ Buy a coffee</a><button type="button" class="btn" id="CopyFundingLink" data-url="' + SiteMeta.FundingUrl + '">📋 Copy the support link</button></div>' +
    '<button type="button" class="support-qr-thumb" id="AboutQrThumb" aria-label="Open the enlarged support QR — scan it with a phone camera" title="Click to enlarge — scan with a phone camera"><img src="Assets/support/qr-code.png" alt="A QR code that opens the Buy Me A Coffee support page — click to enlarge" width="84" height="84" loading="lazy"></button></div></section>';
  // Mount the about content.
  content.innerHTML = authorCard + contactCard + projectsTable + supportCard;
  // Wire the copy affordance.
  const copyButton = document.getElementById("CopyFundingLink");
  if (copyButton) {
    copyButton.addEventListener("click", (event) => CopyToClipboard(event.currentTarget.getAttribute("data-url"), "Support link copied."));
  }
  // Wire the QR thumb to the enlarged viewer.
  const qrThumb = document.getElementById("AboutQrThumb");
  if (qrThumb) {
    qrThumb.addEventListener("click", () => OpenSupportQr());
  }
}

/* ============================================================================
   13. The mobile navigation
   ========================================================================== */

// The theme menu rendering lives in Shared.js so every surface shares one registry.

/* ============================================================================
   14. The skeleton helpers
   ========================================================================== */

// Render the table skeleton rows for the loading state.
function RenderTableSkeleton() {
  // Compose the skeleton header shape.
  const header = document.getElementById("TableHead");
  if (header) {
    header.innerHTML = "<tr>" + ["#", "Dataset", "Anatomy", "Modality", "Tasks", "Classes", "Accessed", "Source"].map((label) => '<th scope="col">' + label + "</th>").join("") + "</tr>";
  }
  // Compose the skeleton body rows.
  const body = document.getElementById("TableBody");
  if (body) {
    body.innerHTML = Array.from({"length": 12}, () => '<tr class="skeleton-layer" role="status" aria-label="Loading datasets"><td colspan="8"><div class="skeleton-row"><span class="skeleton skeleton-cell is-narrow"></span><span class="skeleton skeleton-cell"></span><span class="skeleton skeleton-cell is-medium"></span><span class="skeleton skeleton-cell is-medium"></span><span class="skeleton skeleton-cell"></span><span class="skeleton skeleton-cell is-medium"></span><span class="skeleton skeleton-cell is-narrow"></span></div></td></tr>').join("");
  }
}

// Render the card grid skeleton for the loading state.
function RenderCardsSkeleton() {
  // Resolve the grid container.
  const grid = document.getElementById("CardGrid");
  if (!grid) {
    return;
  }
  // Mount the placeholder cards that match the loaded card grid's shape.
  grid.innerHTML = Array.from({"length": 15}, () => '<div class="skeleton skeleton-card" role="status" aria-label="Loading datasets"></div>').join("");
}

// Render the stats skeleton while the data loads.
function RenderStatsSkeleton() {
  // Mount the stat placeholders with the same shape as the real strip.
  const strip = document.getElementById("StatsStrip");
  if (!strip) {
    return;
  }
  strip.innerHTML = Array.from({"length": 5}, () => '<div class="skeleton skeleton-stat" role="status" aria-label="Loading counts"></div>').join("") + '<div class="skeleton skeleton-stat" role="status" aria-label="Loading distribution"></div>';
}

/* ============================================================================
   15. The initialization and the event wiring
   ========================================================================== */

// Load the dataset catalog with its skeleton and the 300 ms minimum hold.
function LoadCatalogData() {
  // Render the loading skeletons immediately, matching the layout the catalog opens with.
  RenderStatsSkeleton();
  if (AppState.Layout === "table") {
    RenderTableSkeleton();
  } else if (AppState.Layout === "compact" || AppState.Layout === "az") {
    RenderCompactSkeleton();
  } else {
    RenderCardsSkeleton();
  }
  // Record the load start for the minimum-hold rule.
  const startedAt = performance.now();
  // The embedded script-tag payload is the primary source: it works on file:// origins where browsers block fetch.
  const embedded = (typeof window.CatalogData === "object" && window.CatalogData !== null && Array.isArray(window.CatalogData.Datasets)) ? window.CatalogData : null;
  // Resolve the payload either instantly from the embedded twin or through the fetch on http(s) origins.
  const payloadPromise = embedded ? Promise.resolve(embedded) : fetch("Assets/Data/datasets.json", {"cache": "default"}).then((response) => {
    // Fail loudly when the data file cannot be read.
    if (!response.ok) {
      throw new Error("The catalog data could not be loaded (" + response.status + ").");
    }
    return response.json();
  });
  // Consume the payload through the shared skeleton-hold path.
  payloadPromise.then((payload) => {
    // Normalize the records into the working shape.
    AppData = NormalizeRecords(payload.Datasets || []);
    // Hold the skeleton for its 300 ms minimum so it never flashes.
    const elapsed = performance.now() - startedAt;
    const waitMs = Math.max(0, 300 - elapsed);
    setTimeout(() => {
      // Fade the skeletons out over 200 ms by swapping the content in.
      RenderStats();
      RenderFacets();
      RefreshToolbar();
      RefreshResults();
      // Returning from a dataset page restores the visitor's scroll position.
      RestoreReturnScroll();
      // Open the deep-linked dataset modal when the URL carries one.
      if (AppState.FocusedDataset) {
        OpenDetailModal(AppState.FocusedDataset);
      }
    }, waitMs);
  }).catch((error) => {
    // Replace the skeleton with the failed-load recovery state.
    console.error(error);
    const strip = document.getElementById("StatsStrip");
    if (strip) {
      strip.innerHTML = "";
    }
    const empty = document.getElementById("EmptyState");
    if (empty) {
      empty.hidden = false;
      empty.innerHTML = '<span class="empty-icon">⚠️</span><span class="empty-title">The catalog could not be loaded</span><span class="empty-description">The catalog data could not be read. If you opened the page directly from the file system, launch it through the site folder with the Assets directory beside it, or serve it over http — then reload.</span><span class="empty-actions"><button type="button" class="btn btn-primary" data-retry>↻ Retry</button></span>';
    }
  });
}

// Wire the command palette's events.
function WirePalette() {
  // Resolve the palette elements.
  const backdrop = document.getElementById("PaletteBackdrop");
  const input = document.getElementById("PaletteInput");
  if (!backdrop || !input) {
    return;
  }
  // Close on the backdrop click (one outside click).
  backdrop.addEventListener("click", (event) => {
    if (event.target === backdrop) {
      ClosePalette();
    }
  });
  // Re-render the results on the debounced input.
  input.addEventListener("input", Debounce(() => RenderPalette(input.value.trim()), 100));
  // Handle the keyboard navigation inside the input.
  input.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown") {
      event.preventDefault();
      MovePaletteSelection(1);
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      MovePaletteSelection(-1);
    } else if (event.key === "Enter") {
      event.preventDefault();
      ExecutePaletteItem(PaletteSelection);
    }
  });
  // Execute an item on the click.
  document.getElementById("PaletteResults").addEventListener("click", (event) => {
    const item = event.target.closest(".palette-item");
    if (item) {
      ExecutePaletteItem(Number(item.getAttribute("data-palette-index")));
    }
  });
}

// Wire the settings dialog's events.
function WireSettings() {
  // Resolve the dialog backdrop.
  const backdrop = document.getElementById("SettingsBackdrop");
  if (!backdrop) {
    return;
  }
  // Close on the backdrop click (one outside click).
  backdrop.addEventListener("click", (event) => {
    if (event.target === backdrop) {
      CloseSettings();
    }
  });
  // Wire the rail tab switches.
  document.getElementById("SettingsRail").addEventListener("click", (event) => {
    const tab = event.target.closest(".settings-tab");
    if (tab) {
      RenderSettingsTab(tab.getAttribute("data-tab"), document.getElementById("SettingsSearch").value.trim());
    }
  });
  // Wire the flat search with its jump-and-highlight behavior.
  document.getElementById("SettingsRail").addEventListener("input", (event) => {
    if (event.target.id === "SettingsSearch") {
      RunSettingsSearch(event.target.value.trim());
    }
  });
  // Wire the footer actions.
  document.getElementById("SettingsApply").addEventListener("click", ApplySettingsDraft);
  document.getElementById("SettingsCancel").addEventListener("click", CloseSettings);
  document.getElementById("SettingsClose").addEventListener("click", () => CloseSettings());
}

// Wire the header and the global chrome.
function WireHeader() {
  // The theme quick menu and the back-to-top affordance come from Shared.js.
  WireThemeMenu();
  WireBackToTop();
  // The brand block: on the catalog page the "./" link would only reload the
  // same document, so it smoothly scrolls the catalog back to the top instead.
  document.querySelectorAll("a.brand").forEach((brand) => {
    brand.addEventListener("click", (event) => {
      event.preventDefault();
      window.scrollTo({"top": 0, "behavior": "smooth"});
    });
  });
  // The mobile navigation.
  document.getElementById("MobileNavToggle").addEventListener("click", () => ToggleMobileNav());
  document.getElementById("MobileNavClose").addEventListener("click", () => ToggleMobileNav(false));
  document.getElementById("MobileNavBackdrop").addEventListener("click", () => ToggleMobileNav(false));
  document.querySelectorAll("#MobileNav a").forEach((link) => link.addEventListener("click", () => ToggleMobileNav(false)));
  // The command palette trigger.
  document.getElementById("PaletteButton").addEventListener("click", OpenPalette);
  // The settings trigger.
  document.getElementById("SettingsButton").addEventListener("click", () => OpenSettings());
  // The navigation links switch views.
  document.querySelectorAll("a[data-nav]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      SwitchView(link.getAttribute("data-nav"));
    });
  });
}

// Wire the toolbar, the facets, and the table interactions.
function WireCatalog() {
  // The search input with its debounced refresh.
  const searchInput = document.getElementById("SearchInput");
  const searchHandler = Debounce(() => {
    AppState.Query = searchInput.value.trim();
    AppState.Page = 1;
    RefreshToolbar();
    RefreshResults();
  }, 150);
  searchInput.addEventListener("input", searchHandler);
  // The clear-search button.
  document.getElementById("SearchClear").addEventListener("click", () => {
    searchInput.value = "";
    searchInput.focus();
    AppState.Query = "";
    AppState.Page = 1;
    RefreshToolbar();
    RefreshResults();
  });
  // The facet chip clicks.
  document.getElementById("FacetPanel").addEventListener("click", (event) => {
    const chip = event.target.closest(".facet-chip");
    if (!chip) {
      return;
    }
    // Toggle the chip inside its group.
    const group = chip.getAttribute("data-facet-group");
    const value = chip.getAttribute("data-facet-value");
    const selection = AppState.Facets[group];
    const position = selection.indexOf(value);
    if (position >= 0) {
      selection.splice(position, 1);
    } else {
      selection.push(value);
    }
    // Reset the page and refresh.
    AppState.Page = 1;
    RefreshToolbar();
    RefreshResults();
  });
  // The inline clear-filters button.
  document.getElementById("ActiveFilters").addEventListener("click", (event) => {
    if (event.target.id === "ClearFiltersInline") {
      ClearAllFilters(false);
    }
  });
  // The toolbar clear button.
  document.getElementById("ClearFiltersButton").addEventListener("click", () => ClearAllFilters(false));
  // The view toggle.
  document.querySelectorAll(".view-toggle button").forEach((button) => {
    button.addEventListener("click", () => {
      AppState.Layout = button.getAttribute("data-layout");
      RefreshResults();
    });
  });
  // The more-views popover carries the additional layouts.
  const viewMenuButton = document.getElementById("ViewMenuButton");
  if (viewMenuButton) {
    viewMenuButton.addEventListener("click", () => ToggleViewMenu());
  }
  const viewMenu = document.getElementById("ViewMenu");
  if (viewMenu) {
    viewMenu.addEventListener("click", (event) => {
      const option = event.target.closest("[data-layout-option]");
      if (!option) {
        return;
      }
      CloseViewMenu();
      AppState.Layout = option.getAttribute("data-layout-option");
      RefreshResults();
    });
  }
  // The sort select.
  document.getElementById("SortSelect").addEventListener("change", (event) => {
    AppState.Sort = event.target.value;
    AppState.Page = 1;
    RefreshResults();
  });
  // The page size select.
  document.getElementById("PageSizeSelect").addEventListener("change", (event) => {
    AppState.PageSize = Number(event.target.value);
    AppState.Page = 1;
    RefreshResults();
  });
  // The column visibility popover.
  document.getElementById("ColumnsButton").addEventListener("click", () => ToggleColumnsMenu());
  const columnsMenu = document.getElementById("ColumnsMenu");
  if (columnsMenu) {
    columnsMenu.addEventListener("change", (event) => {
      // Update the visibility map and persist it.
      const columnId = event.target.getAttribute("data-column");
      AppState.Columns[columnId] = event.target.checked;
      SaveColumnVisibility(AppState.Columns);
      RefreshResults();
    });
    columnsMenu.addEventListener("click", (event) => {
      if (event.target === columnsMenu) {
        CloseColumnsMenu();
      }
    });
  }
  // The export menu.
  document.getElementById("ExportButton").addEventListener("click", () => ToggleExportMenu());
  const exportMenu = document.getElementById("ExportMenu");
  if (exportMenu) {
    exportMenu.addEventListener("click", (event) => {
      const option = event.target.closest("[data-export]");
      if (!option) {
        return;
      }
      CloseExportMenu();
      if (option.getAttribute("data-export") === "csv") {
        ExportCsv();
      } else if (option.getAttribute("data-export") === "json") {
        ExportJson();
      } else if (option.getAttribute("data-export") === "markdown") {
        ExportMarkdown();
      } else if (option.getAttribute("data-export") === "share") {
        CopyToClipboard(location.href, "Share link copied.");
      }
    });
    exportMenu.addEventListener("click", (event) => {
      if (event.target === exportMenu) {
        CloseExportMenu();
      }
    });
  }
  // The table header sorting clicks.
  document.getElementById("TableHead").addEventListener("click", (event) => {
    const header = event.target.closest("th[data-sort]");
    if (!header) {
      return;
    }
    // Flip or set the sort direction.
    const columnId = header.getAttribute("data-sort");
    const [key, direction] = String(AppState.Sort).split("-");
    AppState.Sort = columnId + (key === columnId && direction !== "desc" ? "-desc" : "-asc");
    AppState.Page = 1;
    RefreshResults();
  });
  // The keyboard support for header sorting.
  document.getElementById("TableHead").addEventListener("keydown", (event) => {
    const header = event.target.closest("th[data-sort]");
    if (header && (event.key === "Enter" || event.key === " ")) {
      event.preventDefault();
      header.click();
    }
  });
  // The pagination clicks.
  document.getElementById("PaginationBar").addEventListener("click", (event) => {
    const button = event.target.closest(".page-btn");
    if (!button || button.disabled) {
      return;
    }
    AppState.Page = Number(button.getAttribute("data-page"));
    RefreshResults();
    // Scroll the table into view after the page flip.
    document.getElementById("TableArea").scrollIntoView({"behavior": "smooth", "block": "start"});
  });
  // The dataset link clicks open the detail modal.
  document.getElementById("ResultsRegion").addEventListener("click", (event) => {
    const link = event.target.closest("a.dataset-link, .card-title a[data-slug], a.compact-row[data-slug]");
    if (link) {
      event.preventDefault();
      OpenDetailModal(link.getAttribute("data-slug"));
    }
  });
  // The copy buttons inside the rows.
  document.getElementById("ResultsRegion").addEventListener("click", (event) => {
    const copyUrl = event.target.closest("[data-copy-url]");
    if (copyUrl) {
      CopyToClipboard(copyUrl.getAttribute("data-copy-url"), "Source link copied.");
      return;
    }
    const copyBibtex = event.target.closest("[data-copy-bibtex]");
    if (copyBibtex) {
      const item = AppData.find((record) => record.Slug === copyBibtex.getAttribute("data-copy-bibtex"));
      if (item && item.Bibtex) {
        CopyToClipboard(item.Bibtex, "BibTeX citation copied.");
      }
    }
  });
  // The support QR viewer's affordances.
  const supportQrButton = document.getElementById("SupportQrButton");
  if (supportQrButton) {
    supportQrButton.addEventListener("click", () => OpenSupportQr());
  }
  const supportQrClose = document.getElementById("SupportQrClose");
  if (supportQrClose) {
    supportQrClose.addEventListener("click", CloseSupportQr);
  }
  const supportQrBackdrop = document.getElementById("SupportQrBackdrop");
  if (supportQrBackdrop) {
    supportQrBackdrop.addEventListener("click", (event) => {
      if (event.target === supportQrBackdrop) {
        CloseSupportQr();
      }
    });
  }
  const supportQrCopy = document.getElementById("SupportQrCopy");
  if (supportQrCopy) {
    supportQrCopy.addEventListener("click", (event) => CopyToClipboard(event.currentTarget.getAttribute("data-url"), "Support link copied."));
  }
  // The detail modal close affordances.
  document.getElementById("DetailClose").addEventListener("click", CloseDetailModal);
  document.getElementById("DetailBackdrop").addEventListener("click", (event) => {
    if (event.target === document.getElementById("DetailBackdrop")) {
      CloseDetailModal();
    }
  });
  // The empty state's clear and retry actions (delegated, no inline handlers — the CSP forbids them).
  document.getElementById("EmptyState").addEventListener("click", (event) => {
    if (event.target.id === "EmptyClearButton") {
      ClearAllFilters(false);
    }
    if (event.target.hasAttribute("data-retry")) {
      location.reload();
    }
  });
}

// The additional layouts the more-views popover carries.
const MoreLayouts = [
  {"Value": "mini", "Label": "🖼️ Mini cards"},
  {"Value": "compact", "Label": "🧾 Compact list"},
  {"Value": "organ", "Label": "🫀 Grouped by organ"},
  {"Value": "task", "Label": "🎯 Grouped by task"},
  {"Value": "host", "Label": "🏢 Grouped by host"},
  {"Value": "az", "Label": "🔤 A–Z index"}
];

// Sync the more-views trigger with the active layout.
function SyncViewMenuButton() {
  // Resolve the trigger.
  const trigger = document.getElementById("ViewMenuButton");
  if (!trigger) {
    return;
  }
  // The active additional layout names the trigger; otherwise it names itself.
  const active = MoreLayouts.find((layout) => layout.Value === AppState.Layout);
  trigger.textContent = (active ? active.Label : "➕ More views") + " ▾";
  trigger.classList.toggle("is-active", Boolean(active));
}

// Toggle the more-views popover.
function ToggleViewMenu() {
  // Resolve the menu.
  const menu = document.getElementById("ViewMenu");
  if (!menu) {
    return;
  }
  // Populate the layout options once when opening.
  if (menu.hidden) {
    menu.innerHTML = "<div class=\"palette-group-title\">More layouts</div>" + MoreLayouts.map((layout) =>
      "<button type=\"button\" class=\"btn menu-option\" data-layout-option=\"" + layout.Value + "\" title=\"Switch to " + layout.Label.replace(/^[^ ]+ /, "") + "\">" +
      (AppState.Layout === layout.Value ? "✅ " : "") + layout.Label +
      "</button>"
    ).join("");
    menu.hidden = false;
    const firstOption = menu.querySelector("button");
    if (firstOption) {
      firstOption.focus();
    }
  } else {
    CloseViewMenu();
  }
  // Sync the trigger's expanded state.
  const trigger = document.getElementById("ViewMenuButton");
  if (trigger) {
    trigger.setAttribute("aria-expanded", String(!menu.hidden));
  }
}

// Close the more-views popover.
function CloseViewMenu() {
  // Hide the menu.
  const menu = document.getElementById("ViewMenu");
  if (menu && !menu.hidden) {
    menu.hidden = true;
    menu.innerHTML = "";
  }
  // Restore the trigger's collapsed state.
  const trigger = document.getElementById("ViewMenuButton");
  if (trigger) {
    trigger.setAttribute("aria-expanded", "false");
  }
}

// Toggle the column visibility popover.
function ToggleColumnsMenu() {
  // Resolve the menu.
  const menu = document.getElementById("ColumnsMenu");
  if (!menu) {
    return;
  }
  // Sync the trigger's expanded state.
  const columnsTrigger = document.getElementById("ColumnsButton");
  if (columnsTrigger) {
    columnsTrigger.setAttribute("aria-expanded", String(menu.hidden));
  }
  // Populate the checkboxes once when opening.
  if (menu.hidden) {
    menu.innerHTML = "<div class=\"palette-group-title\">Visible columns</div>" + OptionalColumns.map((column) => "<label class=\"settings-row is-clickable\"><div class=\"settings-row-label\"><span class=\"settings-row-name\">" + column.Label + "</span></div><div class=\"settings-row-control\"><input type=\"checkbox\" data-column=\"" + column.Id + "\"" + (AppState.Columns[column.Id] ? " checked" : "") + "></div></label>").join("");
    menu.hidden = false;
    const firstInput = menu.querySelector("input");
    if (firstInput) {
      firstInput.focus();
    }
  } else {
    CloseColumnsMenu();
  }
}

// Close the column visibility popover.
function CloseColumnsMenu() {
  // Hide the menu.
  const menu = document.getElementById("ColumnsMenu");
  if (menu && !menu.hidden) {
    menu.hidden = true;
    menu.innerHTML = "";
  }
  // Restore the trigger's collapsed state.
  const columnsTrigger = document.getElementById("ColumnsButton");
  if (columnsTrigger) {
    columnsTrigger.setAttribute("aria-expanded", "false");
  }
}

// Toggle the export popover.
function ToggleExportMenu() {
  // Resolve the menu.
  const menu = document.getElementById("ExportMenu");
  if (!menu) {
    return;
  }
  // Show or hide the export options.
  menu.hidden = !menu.hidden;
  // Sync the trigger's expanded state.
  const exportTrigger = document.getElementById("ExportButton");
  if (exportTrigger) {
    exportTrigger.setAttribute("aria-expanded", String(!menu.hidden));
  }
}

// Close the export popover.
function CloseExportMenu() {
  // Hide the menu.
  const menu = document.getElementById("ExportMenu");
  if (menu && !menu.hidden) {
    menu.hidden = true;
  }
  // Restore the trigger's collapsed state.
  const exportTrigger = document.getElementById("ExportButton");
  if (exportTrigger) {
    exportTrigger.setAttribute("aria-expanded", "false");
  }
}

// Wire the global keyboard shortcuts.
function WireGlobalKeys() {
  // Listen on the document for the palette and the search focus.
  document.addEventListener("keydown", (event) => {
    // The palette shortcut opens from anywhere except inside an input.
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      const palette = document.getElementById("PaletteBackdrop");
      if (palette.hidden) {
        OpenPalette();
      } else {
        ClosePalette();
      }
      return;
    }
    // Escape closes the topmost open layer in order.
    if (event.key === "Escape") {
      if (document.getElementById("PaletteBackdrop") && !document.getElementById("PaletteBackdrop").hidden) {
        ClosePalette();
      } else if (document.getElementById("SettingsBackdrop") && !document.getElementById("SettingsBackdrop").hidden) {
        CloseSettings();
      } else if (document.getElementById("DetailBackdrop") && !document.getElementById("DetailBackdrop").hidden) {
        CloseDetailModal();
      } else {
        CloseThemeMenu(true);
        CloseColumnsMenu();
        CloseExportMenu();
        ToggleMobileNav(false);
      }
      return;
    }
    // The single-key shortcuts stay inert while typing in a field.
    const isTyping = event.target.matches("input, textarea, select") || event.target.isContentEditable;
    if (isTyping) {
      return;
    }
    // The search focus shortcut.
    if (event.key === "/") {
      event.preventDefault();
      SwitchView("catalog");
      document.getElementById("SearchInput").focus();
      return;
    }
    // The shortcuts reference shortcut.
    if (event.key === "?") {
      event.preventDefault();
      OpenSettings("Shortcuts");
      return;
    }
    // The theme quick toggle.
    if (event.key.toLowerCase() === "t") {
      QuickToggleTheme();
    }
  });
  // Close the popovers on the outside clicks.
  document.addEventListener("click", (event) => {
    // Close the column menu when the click lands outside it.
    const columnsMenu = document.getElementById("ColumnsMenu");
    if (columnsMenu && !columnsMenu.hidden && !event.target.closest("#ColumnsMenu") && !event.target.closest("#ColumnsButton")) {
      CloseColumnsMenu();
    }
    // Close the export menu when the click lands outside it.
    const exportMenu = document.getElementById("ExportMenu");
    if (exportMenu && !exportMenu.hidden && !event.target.closest("#ExportMenu") && !event.target.closest("#ExportButton")) {
      CloseExportMenu();
    }
    // Close the more-views menu when the click lands outside it.
    const viewMenu = document.getElementById("ViewMenu");
    if (viewMenu && !viewMenu.hidden && !event.target.closest("#ViewMenu") && !event.target.closest("#ViewMenuButton")) {
      CloseViewMenu();
    }
  });
}

// Run the application startup.
function InitializeApp() {
  // Restore the URL state when the remember-filters behavior allows it.
  const hasHash = location.hash && location.hash.length > 1;
  if (hasHash && AppSettings.RememberFilters !== false) {
    ReadUrlState();
  } else {
    // Fall back to the settings-driven defaults.
    AppState.Sort = AppSettings.DefaultSort;
    AppState.Layout = AppSettings.DefaultView;
    AppState.PageSize = Number(AppSettings.PageSize);
  }
  // Reflect the restored state on the toolbar controls.
  document.getElementById("SearchInput").value = AppState.Query;
  document.getElementById("SortSelect").value = AppState.Sort;
  document.getElementById("PageSizeSelect").value = String(AppState.PageSize);
  // Apply the layout choice up front so the matching skeleton shows before the data arrives.
  document.getElementById("TableContainer").hidden = AppState.Layout !== "table";
  document.getElementById("CardGrid").hidden = !(AppState.Layout === "cards" || AppState.Layout === "mini");
  document.getElementById("CardGrid").classList.toggle("is-mini", AppState.Layout === "mini");
  const compactContainer = document.getElementById("CompactList");
  if (compactContainer) {
    compactContainer.hidden = AppState.Layout !== "compact";
  }
  // Wire every surface (the theme menu and back-to-top come from Shared.js).
  WireHeader();
  WireCatalog();
  WireSettings();
  WirePalette();
  WireGlobalKeys();
  // Pin the facet sidebar's sticky offset under the freshly-rendered toolbar.
  UpdateFacetOffset();
  // Load the catalog data with its skeleton.
  LoadCatalogData();
}

// The facet sidebar's sticky offset tracks the sticky toolbar: viewport
// resizes reflow it, and its content wraps to a different height whenever the
// result count or the active filters change after the data loads.
window.addEventListener("resize", Debounce(UpdateFacetOffset, 150));
if ("ResizeObserver" in window) {
  document.addEventListener("DOMContentLoaded", () => {
    const toolbar = document.querySelector(".toolbar");
    if (toolbar) {
      new ResizeObserver(Debounce(UpdateFacetOffset, 100)).observe(toolbar);
    }
  });
}

// Boot the application after the DOM is parsed.
document.addEventListener("DOMContentLoaded", InitializeApp);

// Register the service worker for offline support on http(s) origins only.
if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("sw.js").catch(() => {
      // Quietly skip — the catalog still works without offline support.
    });
  });
}
