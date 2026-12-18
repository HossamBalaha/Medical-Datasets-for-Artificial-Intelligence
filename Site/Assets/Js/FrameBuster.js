// FrameBuster.js — the clickjacking guard.
// Breaks out of any embedding frame: the catalog must be the top-level document.
// Loaded synchronously in the head of every page so the check runs before first paint.
(function () {
  // Check whether this page renders inside a foreign frame.
  if (window.top !== window.self) {
    // Replace the embedding frame's location with this page so the content is never clickjacked.
    try {
      window.top.location = window.self.location;
    } catch (error) {
      // A cross-origin frame blocked the navigation: refuse to render inside it.
      document.documentElement.innerHTML = "";
      // Tell assistive technology and the console why the page is blank.
      document.title = "Blocked: framed embedding is not allowed";
      window.console && console.warn("This page refused to render inside a frame (clickjacking guard).");
    }
  }
})();
