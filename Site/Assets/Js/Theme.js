// Theme.js — the pre-paint theme and accessibility bootstrap.
// Applies the stored theme, text scale, density, and accessibility switches to the
// document root BEFORE the first paint so a returning visitor never sees a flash
// of the wrong presentation. Loaded synchronously in the head of every page — the
// catalog, the generated dataset pages, and the 404 page all share this file.
(function () {
  // The storage key every surface of the catalog reads and writes.
  var storageKey = "MedicalDatasetsSettings";
  // The schema defaults mirrored from the catalog's App.js registry.
  var defaults = {
    "Theme": "modern-light",
    "TextScale": "100",
    "Density": "comfortable",
    "A11yHighContrast": false,
    "A11yVisibleFocus": false,
    "A11yReduceMotion": false,
    "A11yReduceTransparency": false,
    "A11yUnderlineLinks": false,
    "A11yReadableSpacing": false,
    "A11yDyslexiaFont": false,
    "A11yMuteColors": false,
    "A11yColorBlindPalette": false,
    "A11yLargeTargets": false,
    "A11yAlignedNumbers": false,
    "A11yScreenReaderMode": false
  };
  // The switch settings that map onto root element classes.
  var switchClasses = {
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
  // Read the persisted settings and keep only the known keys.
  var settings = {};
  for (var key in defaults) {
    if (Object.prototype.hasOwnProperty.call(defaults, key)) {
      settings[key] = defaults[key];
    }
  }
  try {
    var raw = window.localStorage.getItem(storageKey);
    if (raw) {
      var parsed = JSON.parse(raw);
      for (var parsedKey in settings) {
        if (Object.prototype.hasOwnProperty.call(settings, parsedKey) && parsed && Object.prototype.hasOwnProperty.call(parsed, parsedKey)) {
          settings[parsedKey] = parsed[parsedKey];
        }
      }
    }
  } catch (error) {
    // A blocked or corrupted store falls back to the defaults silently.
  }
  // Resolve the System choice against the OS color scheme preference.
  var themeId = settings.Theme;
  if (themeId === "system") {
    themeId = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "modern-dark" : "modern-light";
  }
  // Apply the resolved theme, the text scale, and the density to the root element.
  var root = document.documentElement;
  root.setAttribute("data-theme", themeId);
  root.setAttribute("data-textscale", String(settings.TextScale));
  root.classList.toggle("DensityCompact", settings.Density === "compact");
  // Apply every accessibility switch as a stacking root class before the paint.
  for (var switchKey in switchClasses) {
    if (Object.prototype.hasOwnProperty.call(switchClasses, switchKey)) {
      root.classList.toggle(switchClasses[switchKey], settings[switchKey] === true);
    }
  }
})();
