/* ============================================================================
   The dataset pages' scroll reveal
   The sections rise in as they enter the viewport. The reveal arms itself only
   when the browser reports an interest in motion, so readers who prefer
   reduced motion, readers without IntersectionObserver, and readers without
   JavaScript all see every section at once.
   ========================================================================== */

(function () {
  "use strict";
  // Stand down when the motion is unwanted or unsupported.
  var reduceMotion = document.documentElement.classList.contains("A11yReduceMotion") || window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion || !("IntersectionObserver" in window)) {
    return;
  }
  // Arm only the sections the reader will scroll through.
  var sections = Array.prototype.slice.call(document.querySelectorAll(".page-section"));
  sections.forEach(function (section) {
    section.setAttribute("data-reveal", "");
  });
  // Reveal each section once, as it enters the viewport.
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-revealed");
        observer.unobserve(entry.target);
      }
    });
  }, { "rootMargin": "0px 0px -8% 0px", "threshold": 0.06 });
  sections.forEach(function (section) {
    observer.observe(section);
  });
})();
