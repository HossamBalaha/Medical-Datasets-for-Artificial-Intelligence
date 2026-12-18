/* ============================================================================
   Medical AI Datasets — Page.js
   The behavior layer of the generated dataset detail pages: the shared theme
   menu and back-to-top wiring (from Shared.js), the citation and source copy
   actions, and the print affordance. Loaded deferred by every generated page.
   ========================================================================== */

"use strict";

// Boot the page behavior after the DOM is parsed.
document.addEventListener("DOMContentLoaded", () => {
  // Collect the back links first: their plain hrefs match exactly, before
  // the saved state rewrites them below.
  const backLinks = Array.from(document.querySelectorAll('a[href="../index.html"], a[href="./index.html"]'));
  // Carry the visitor's last catalog state onto every back link, so returning
  // to the catalog restores the filters and page they left instead of a fresh
  // table.
  try {
    const savedHash = sessionStorage.getItem("CatalogViewHash");
    if (savedHash && savedHash.length > 1) {
      backLinks.forEach((link) => {
        link.href = "../index.html" + savedHash;
      });
    }
  } catch (error) {
    // Storage may be unavailable — the plain links still work.
  }
  // When this visit came from the catalog, return through the browser history
  // so the earlier tab reappears exactly as it was left — the same filters,
  // page, and scroll position — instead of loading a new page.
  try {
    const referrer = document.referrer ? new URL(document.referrer, location.href) : null;
    const cameFromCatalog = Boolean(referrer) && referrer.origin === location.origin && (/\/index\.html?$/.test(referrer.pathname) || referrer.pathname === "/");
    if (cameFromCatalog && history.length > 1) {
      backLinks.forEach((link) => {
        link.addEventListener("click", (event) => {
          event.preventDefault();
          history.back();
        });
      });
    }
  } catch (error) {
    // A malformed referrer leaves the plain links in place.
  }
  // Wire the shared chrome: the theme quick menu and the back-to-top button.
  WireThemeMenu();
  WireBackToTop();
  // Wire the copy citation buttons against the embedded BibTeX block.
  document.querySelectorAll("[data-copy-bibtex]").forEach((button) => {
    button.addEventListener("click", () => {
      // Read the citation from the JSON script block beside the page.
      const block = document.getElementById("DatasetBibtex");
      if (!block) {
        ShowToast("This entry carries no BibTeX citation.", true);
        return;
      }
      // Parse and copy the citation text.
      const citation = JSON.parse(block.textContent);
      if (citation) {
        CopyToClipboard(citation, "BibTeX citation copied.");
      } else {
        ShowToast("This entry carries no BibTeX citation.", true);
      }
    });
  });
  // Wire the copy source link buttons.
  document.querySelectorAll("[data-copy-source]").forEach((button) => {
    button.addEventListener("click", () => {
      // Copy the dataset's source URL.
      CopyToClipboard(button.getAttribute("data-copy-source"), "Source link copied.");
    });
  });
  // Wire the print button.
  document.querySelectorAll("[data-print-page]").forEach((button) => {
    button.addEventListener("click", () => {
      // Trigger the browser's print dialog for this page.
      window.print();
    });
  });
});

// Register the service worker for offline support on http(s) origins only.
if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("../sw.js").catch(() => {
      // Quietly skip — the page still works without offline support.
    });
  });
}
