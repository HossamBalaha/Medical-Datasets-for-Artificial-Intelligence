# Changelog

All notable changes to the Medical AI Datasets repository are documented on this page. The format follows the
Keep-a-Changelog shape with ISO dates; repository changes live here while dataset metadata corrections route through
the [dataset report](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=DatasetReport.yml)
intake, and application limits live in [KNOWN-ISSUES.md](KNOWN-ISSUES.md).

## [0.4.0] - 2026-12-31 — The Grand Intake: Benchmarks, Archives, Signals, and Clinical Language

The catalog nearly doubles to 479 datasets — 236 new verified entries spanning the international challenge ecosystem
(segmentation, detection, registration), the ophthalmic and histopathology archives, the endoscopic and surgical video
suites, the physiological-signal corpora (EEG, fMRI), and the clinical language corpora (question answering, report
generation, captioning) — every source link checked live before it entered the catalog, and eleven multi-edition
families consolidated into single entries.

### Added

- **236 new datasets** — the catalog grows from 243 to 479 entries:
    - **The challenge ecosystem** — the international benchmark collections join the catalog: HECKTOR, LiTS, FLARE (the
      2021–2024 series as one entry), BTCV and BTCV Cervix, 3D-IRCADB, SLIVER07, StructSeg 2019 (its four tasks as one
      entry), QIN-LungCT-Seg, ANHIR, L2R-OASIS, SegTHOR, LNDb, LNQ 2023, ULS 2023, TriALS 2024, INSTED, EPVS, LISA 2024,
      SPPIN, SMILE-UHURA 2023, COSMOS, CAS 2023, AIIB23, RibFrac, RETOUCH, REFUGE, TN-SCUI 2020, TN3K, TG3K, PDDCA,
      AAPM-RT-MAC, ISPY1, RHUH-GBM, IvyGAP, QIN-PROSTATE-Repeatability, iSeg, MRBrainS13, cSeg 2022, MyoPS 2020,
      LAScarQS 2022, CMRxMotion, EMIDEC, ImageCAS, CardiacUDA, MVSeg-3DTEE, IVDM3Seg, QUBIQ 2021, CTPelvic1K, CTSpine1K,
      CRASS12, QIBA-VolCT-1B, RIDER-LungCT-Seg, PleThora, FUMPE, MIDOG++, SegPANDA200, Teeth3DS, ToothFairy, CuRIOUS
      2022, TDSC-ABUS 2023, CARE-LiQA, the UW-Madison GI Tract competition, BACH, PANDA, PALM, MedFM 2023, and ISIC 2024
      (with SLICE-3D).
    - **The ophthalmic archives** — 57 eye and retina collections: AIROGS, RFMiD 2.0, DRAC, the iChallenge ADAM and
      DeepDRiD sets, DIAMOND, FIVES, ROSE, OCTA-500, LES-AV, RITE, DRISHTI-GS, RIM-ONE DL, ACRIMA, LAG, BEH, ORVS,
      JSIEC, MAPLES-DR, AMD-SD, FARFUM-RoP, ACPS, DRiDB, OLIVES, the multi-label retinal disease set, the papilledema
      and retinal quality sets, the Harvard glaucoma progression collection, HRF and its quality-assessment twin, STARE,
      and more.
    - **The histopathology and cell archives** — 48 microscopy collections: BRACS, BCI, Chaoyang, CRAG, CoCaHis, CoNIC
      2022, DigestPath 2019, LC25000, MHIST, PatchCamelyon, SICAPv2, SegPC21, OCCISC, the Herlev and Cervix93 cytology
      sets, the complete-blood-count and malaria smear sets, MitoEM2021, MIST-HER2, LungHist700, NAFLD, the bone-marrow
      cytomorphology collection, the lymphoma and leukemia sets, MIDOG++, BioMediTech-adjacent sperm morphology
      (HuSHeM), SOPHIE Spitz, and the dermatology collections (Derm7pt, Fitzpatrick 17k, SCIN, MED-NODE, the Heidelberg
      SkinCancer set, and the skin condition archives).
    - **The endoscopic and surgical suites** — 28 collections: Cholec80, CholecT45, EndoSLAM, EndoMapper, the EndoVis
      sub-challenges (2017 instruments, 2018 scenes, SCARED), SARAS-ESAD, SERV-CT, LDPolypVideo, Kvasir-Capsule,
      Nerthus, CP-CHILD, LIMUC, C3VD, the sinus-surgery set, the endoscopic bladder tissue set, PitVis, SurgVU 2024,
      FedSurg, the robotic scene segmentation set, EAD 2019, the Intel & MobileODT cervical screening competition, and
      FetReg 2021.
    - **The radiology collections** — BRAX, MIAS, CMMD, MURA, the JSRT image-direction set, TCB, the chest
      classification sets (COVID-GR, COVID-CT, CoronaHack, SIIM-FISABIO-RSNA, the chest X-ray PD set), the dental X-ray
      set, the hand and fracture sets (X-ray Hand, the Fractured Bone Detection challenge), the 3D lower-limb
      musculoskeletal geometry set, and CT-RATE.
    - **The clinical language corpora** — 32 question-answering, captioning, and multimodal collections: the QA
      benchmarks (MedQA, MedMCQA, PubMedQA, HealthSearchQA, LiveQA, cMedQA, webMedQA, MedConceptsQA, RJUA-QA, CMB,
      CMExam, MedBench, the ShenNong TCM suite, the Chinese medical dialogue collections), the visual QA sets (VQA-RAD,
      SLAKE, PathVQA, PMC-VQA, MedPromptX, Medical-CXR-VQA, WSI-VQA, PathMMU, ColonINST, the ImageCLEF VQA-Med set), the
      captioning and report corpora (IU-Xray, ROCOv2, PMC-OA, PMC-Inline, MedICaT, PathText, RP3D-Caption, Quilt-1M with
      its instruction and VQA derivatives, MMMU Health and Medicine), and the HEST-1k and STimage-1K4M
      spatial-transcriptomics corpora.
    - **The physiological-signal corpora** — nine collections opening the signal modalities: the EEG corpora (ZuCo, ZuCo
      2.0, EIT-1M, ChineseEEG, SEED, SEED-IV, EAV, FACE) and the fMRI linguistic-meaning decoding set.
- **The verified intake** — every new source link was checked live before entering the catalog: 585 candidate links
  probed directly (378 answered with a live page), and the bot-walled publishers (the challenge platforms, the archives,
  the journal sites) verified page-by-page through rendered fetches — 137 pages confirmed that way, with the Synapse
  entities cross-checked through the platform's own entity API. Sixteen candidate datasets whose every data link failed
  verification were left out rather than catalogued blind (DEAP, CHASE DB1, DDTI, the corneal nerve sets, CoCaHis, the
  UAH colonoscopic set, the Hamlyn archive, MSseg08, MMIS 2024, the TCB challenge, the BioMediTech set, the augmented
  skin conditions upload, the MOOD challenge — whose address now lands on the host's 404 page — and an http-only breast
  ultrasound page with no https equivalent), and five more were dropped with cause: two whose source records are
  unfilled or linkless, one hand-pose corpus outside the catalog's medical scope, one whose record points at a different
  dataset's download, and one whose authoritative page was removed (leaving only an aggregator mirror).
- **The consolidation practice** — eleven multi-edition families merged into single entries, following the catalog's MSD
  precedent: FLARE (2021–2024), StructSeg 2019 (four tasks), BACH (two tasks), MedFM 2023 (three tracks), PANDA (with
  the Gleason 2019 record), PALM (with the 2019 challenge), ISIC 2024 (with SLICE-3D), Quilt-1M (with the instruction
  and VQA derivatives), MyoPS 2020 (with the 2024 CARE extension), LAScarQS 2022 (with the 2024 CARE extension), and
  QIN-LungCT-Seg (with its DICOM distribution row).
- **106 rows absorbed rather than duplicated** — the intake reconciled its candidates against the existing catalog: 64
  datasets already carried under another name or host (the MSD task rows, the BraTS editions, the autoPET and
  TotalSegmentator variants, KiTS19 and KiTS21 under KiTS23, Montgomery and Shenzhen inside the TB database, the ISIC
  editions' siblings, and the rest) and 42 further editions of carried families were skipped, so no dataset enters
  twice.

### Changed

- **The coverage profile** — the facet counts recomputed from the regenerated data: 33 modalities (CT Scan 83,
  Histopathology 71, MRI 70, Fundus 43, Endoscopy 41 lead; Clinical Text, EEG, Multimodal, CBCT, and Intraoral 3D scans
  join as new facet values), 33 anatomies and organs (Lungs 65, Brain 54, Gastrointestinal 38, Cells 35, Eye 33 lead;
  Clinical Documents grows to 27), 29 task types (Segmentation 268 leads; Question Answering, Visual Question Answering,
  Report Generation, Image Captioning, Registration, Depth Estimation, 3D Reconstruction, Surgical Phase Recognition,
  and Semantic Decoding join as new facet values), 164 source hosts (kaggle.com 96, github.com 63, doi.org 33,
  zenodo.org 28 lead), 6 class structures (Multiclass 211, Binary 188, Ordinal 21, Multi-label 8, Time-Series 1, Other
  50), and 432 BibTeX citations (90% of the catalog).
- **The documentation** — every surface recomputed from the regenerated catalog: the README counts and badges, the
  feature matrix inventory, the docs landing page (badges, aria-label, facet table, the coverage figure's alt text), the
  catalog reference's facet inventories, the data model's citation share, and the coverage figure with its counts
  sidecar.
- **One study line restated** — the HNTSMRG entry's study line, which the 0.3.0 intake had left as empty fields (
  "HNTSMRG (). Training Dataset…"), now states the plain record description: the challenge's training-data record on
  Zenodo.

### Fixed

- **The Google-tag stub's CSP pin** — the pin never matched what browsers enforce: its sha256 hash was computed over the
  trimmed stub text, while browsers hash the script's exact bytes (leading newline and indentation included), so the
  allowlisted digest admitted nothing. The Content-Security-Policy meta also sat below the tag scripts in every head,
  and a meta-delivered policy only governs content parsed after it, so the tag scripts ran outside the policy's reach
  entirely. The policy now opens the head on every page (the catalog, the 404, and all 479 dataset pages) so it governs
  every script, and the page generator computes the stub's hash from the exact bytes of the stub it itself emits, so the
  pin can never drift from the template again; both behaviors were verified in a real browser — the stub executes under
  the governing policy with the computed hash and is blocked when the hash is wrong.
- **The site gate's Google-tag check** — the gate hashed the trimmed stub text, so it passed pages whose pin no browser
  would honor, and it never checked the policy's position; it now hashes the stub exactly as browsers do and requires
  the Content-Security-Policy meta to open the head before the first script. The corrected gate fails the previous tree
  (962 findings across the 481 pages) and passes the corrected one.
- **The stale catalog metadata on the entry page** — `index.html` still described the 0.3.0 catalog in its description,
  social-sharing, and structured-data metadata ("243 datasets … 26 modalities … 19 task types"); all four fields now
  state the 0.4.0 profile (479 datasets, 33 modalities, 29 task types).
- **The stale badge alt texts on the docs landing** — four of the badge images' `alt` attributes announced the 0.3.0
  profile (26 modalities, 19 task types, 67 source hosts, updated 2026-12-18) while the badges themselves render the
  0.4.0 values; the alt texts now match their badges (33 modalities, 29 task types, 164 source hosts, updated
  2026-12-31).

### Housekeeping

- **The intake tooling lane** — the pipeline that produced this release ships in the repository's gitignored `Agents/`
  lane: the source-record parser, the decision table (which records join, which consolidate, which are absorbed, and
  why), the curated facts layer with its citation corrections, the link verifier with its rendered-fetch merge, the
  entry generator, and the counts updater — the next intake reproduces this release's decisions instead of rediscovering
  them.

## [0.3.0] - 2026-12-18 — The Catalog Expansion and Source Verification

The catalog more than doubles to 243 datasets — 132 segmentation benchmark datasets and three verified Kaggle
collections join the 108, every source link checked live before it entered the catalog — while the interface opens on
the card grid, gains six medical-clinic themes, and marks unavailable sources with dated flags.

### Added

- **135 new datasets** — the catalog grows from 108 to 243 entries:
    - **132 segmentation benchmark datasets** — ACDC, AMOS, BraTS, TotalSegmentator, MSD, KiTS23, LIDC-IDRI, ISIC2018,
      PanNuke, ISLES, CAMUS, CHAOS, and 122 more, each carrying its anatomy, modality, targets, label count, image
      count, license, source link, and the descriptor-paper BibTeX from the source record. Fields the source record does
      not state (image size, data format, demographics, split) are marked as unspecified rather than guessed.
    - **The Romanian Dense Breast Mammography Collection (RDBMC)** — 2,235 images from 250 examinations of dense breasts
      (BI-RADS C/D), with digital mammography and tomosynthesis, CC BY 4.0, verified against the live Kaggle page (the
      page's current counts: 244 patients, 250 examinations, 448 breasts; the page's stale README copy shows older
      figures, and the live description is what the entry carries).
    - **The Uterus Cancer HISTOPANTUME subset** — 6,334 TCGA-derived patches (3,000 tumor, 3,334 non-tumor) at 224 ×
      224, CC0, citing the verified HISTOPANTUME Zenodo record (DOI 10.5281/zenodo.14555794) and its arXiv benchmark
      publication.
    - **EBHI-Seg** — 2,228 colorectal histopathology sections with matching ground-truth masks at 400×, six ordinal
      differentiation stages, CC BY 4.0, citing the verified descriptor paper (Shi et al., 2023, Frontiers in Medicine
      10:1114673).
- **The deduplicated intake** — the intake's 159 rows merge into 140 datasets (the AMOS, CHAOS, CAMUS, autoPET,
  GammaKnife-Hippocampal, PENGWIN, SegThy, SPIDER, TopCoW24, and UroCell multi-modality rows collapse into single
  entries, and the nine Medical Segmentation Decathlon task rows become one entry), and eight rows are skipped as
  datasets the catalog already carries under another host: BTXRD, BUSI, Chest Xray Masks and Labels, the COVID-19
  Radiography Database, the Figshare Brain Tumor dataset (the catalog's Jun-Cheng entry), IDRiD, Kvasir-SEG, and OASIS.
- **The verified intake** — every new source link was checked live before entering the catalog: 125 of 136 links
  verified directly; five official hosts unreachable from the build environment (the creatis hosts behind ACDC and
  CAMUS, the WMH challenge, SpineMR, and FetoPlac) keep their canonical URLs with no live-verification claim; the rows
  whose listed links are plain-http-only (BraTS, SUN-SEG, the two TCIA DOIs) were re-pointed to verified https
  equivalents (the Synapse portal, the VPS repository, and the canonical DOI resolver); and the Medical Segmentation
  Decathlon portal's misconfigured TLS certificate pushed its entry to the verified Nature Communications descriptor
  paper.
- **The urinary bladder histopathology dataset** — the 108th entry before the intake: 3,045 pathologist-annotated H&E
  images (1,435 healthy vs 1,610 urothelial cell carcinoma) at 224 × 224 px, captured at 20× light microscopy and
  published through the UCI Machine Learning account on Kaggle under CC0. The same intake requested the liver fibrosis
  ultrasound dataset, which was already present — its entry was verified and corrected instead of duplicated.
- **The availability flags** — entries whose source page no longer resolves now carry a dated source-status note in the
  catalog data (`AvailabilityNote`, parsed from the Markdown source's **Availability** row): a "⚠️ No longer available"
  badge beside the dataset's name in the table and the cards (tooltip carrying the full note), a notice banner in the
  detail modal plus an Availability row in its metadata table, and a warning banner on the standalone dataset page —
  where the availability table row is suppressed so the banner is the single surface. The note text joins the search
  haystack, so typing "no longer available" finds the flagged entries. **HistoPoC** (the spontaneous abortion
  histopathology dataset) is the first flagged entry: its source page returns a 404 (verified December 18, 2026), the
  entry is kept for reference and provenance, and its citation now points to the verified benchmark paper — Mahmood, T.,
  et al. (2024), *Diagnostics*, 14(24), 2877, DOI 10.3390/diagnostics14242877 — replacing the dead Kaggle upload as the
  durable reference.
- **Six medical-clinic themes** — Hospital White (the crisp white-and-steel hospital corridor), Clinic Mint (the soft
  mint-green outpatient clinic), Breast Care Pink (the pink-ribbon breast care clinic), Pediatric Ward (the soft
  blue-violet pastels of a children's clinic), Oncology Ward (the deep plum oncology night), and Emergency Bay (the
  deep-red emergency department) join the twelve carried themes — 18 in total, each a full variable block, driven from
  the same single registry the picker, the quick menu, and the settings rows read.
- **The card-grid skeleton** — the loading state for the cards layout mirrors the loaded grid's shape (15 placeholder
  cards in the same columns), so a cards-first visit holds its layout through the minimum-hold window exactly as the
  table always has.
- **Four more catalog layouts** — the compact list (one dense line per dataset: the name, the anatomy and modality, the
  leading tasks, the source host, and the availability flag, aligned into strict columns), the mini card grid (the
  familiar cards at a denser scale), the organ groups (the page's cards under their anatomy's heading), and the task
  groups (the cards under their primary task's heading) — all selectable from the more-views menu beside the Cards/Table
  toggle (the app's own themed popover, so it follows every clinic theme), all shareable through the URL
  (`view=compact`, `view=mini`, `view=organ`, `view=task`), and all settable as the default view in Settings → Table and
  Data. Opening any row or card still opens the same detail modal.
- **The motion layer** — the catalog's cards, rows, and table rows rise in with a short stagger, the stat strip and the
  hero follow, the dataset pages' sections arrive in sequence, the modal pops open, and the buttons give a small press
  under the cursor. The reduce-motion switch and the system preference keep every bit of it off for the readers who want
  that.

### Changed

- **The cards are the default layout** — the catalog opens on the card grid (the table was the default since the first
  redesign). The toolbar's layout toggle leads with Cards; the shareable URL writes `view=table` only when the table is
  the non-default choice; the settings row ("Table and Data → Default view") flipped its default to Cards with relabeled
  options, so a stored preference continues to win over the new default; and the initial layout visibility is applied
  before the data loads so the matching skeleton shows from the first paint.
- **The coverage profile** — the facet counts recomputed from the regenerated data: 26 modalities (CT Scan 51, MRI 43,
  Histopathology 37 lead), 33 anatomies (Lungs 43, Brain 30, Breast 19 lead), 67 source hosts (Kaggle 76, doi.org 33,
  Zenodo 27 lead), 231 BibTeX citations, and Segmentation becomes the leading task at 167 datasets.
- **The documentation** — every surface recomputed from the regenerated catalog, the theme inventories list the six new
  names, the data model documents the `AvailabilityNote` field, the catalog reference marks Cards as the default layout
  and documents the availability surfaces, and KNOWN-ISSUES row 13 documents the flags' manual-verification policy.

### Fixed

- **The dead brand link** — the header's brand block pointed at `./`, which only reloaded the page; it now smoothly
  scrolls the catalog back to the top from anywhere.
- **The dataset pages' phone overflow** — every standalone page scrolled horizontally at phone widths (a 375px viewport
  measured a 619px page): the metadata tables' linkified source URLs cannot wrap, and the page's column-flex sections
  refused to shrink below the table's min-content. The page builder now wraps every rendered table in the existing
  `.table-scroll-wrap` scroll container, the sections gained `min-width: 0` so the wrapper can clip, and the paragraphs
  and list items break long URLs anywhere — all four surfaces verified at 375px with zero horizontal scroll.
- **The availability badge's card fit** — the badge stays inside its card at every width: the card header wraps when the
  title and the badge compete for one line, and the badge keeps its single-line shape with the full note in its tooltip.
- **The interface polish pass** — the dataset modal widened (760 → 860 px) with its scroll made bulletproof so the
  action buttons can never be pushed out of reach; the floating back-to-top button rose clear of the footer's Support
  chip; and the catalog tagline and the About view's subtitle use the full container width instead of wrapping early.
- **The view system's follow-through** — the pagination bar serves every layout (it had lived inside the table
  container, where the other views silently hid it); the Visible-columns control now fits its labels and appears only
  while the table view is active; the no-longer-available banner lost its duplicated lead and shows the strong warning
  over its verification detail on one centered design; the citation block grows with its citation instead of scrolling
  inside its own cramped box; and the compact list's rows align into strict columns instead of zigzagging by content.
- **Two more catalog layouts** — 🏢 Grouped by host (the cards under their source host's heading, the largest hosts
  first — a quick read of where the data actually lives) and 🔤 A–Z index (the compact rows grouped under first-letter
  headings — the catalog as a book index) — for **eight layouts** in total, all in the more-views menu, all shareable
  (`view=host`, `view=az`), and all settable as the default view.
- **The support and contact port from the owner's TeXam Studio** — the footer carries the phone-scannable coffee QR
  beside the support chip (click it for the enlarged viewer, the same interaction as TeXam), the About view gained a 📬
  Contact card with every channel (website, email, GitHub, Scholar, ORCID, ResearchGate, LinkedIn) and its support card
  carries the QR thumb, and the README's Support and Contact sections carry the QR block and the channel table.
- **The richer motion layer** — the cards and the stat cards rise with a shadow under the cursor, the hero carries a
  slow decorative pulse, the stat strip counts its numbers up on arrival, and the dataset pages' sections reveal as the
  reader scrolls (the reveal arms itself only when motion is welcome). The pagination bar's rule line gained its margin
  back so it never touches the view above it.
- **The anatomy icon map** — the organ families carry consistent icons across every surface (the cards, the table, the
  compact list, the facets, and the new grouped headings): the lungs stay 🫁, the brain 🧠, the heart ❤️, the kidney 🫘,
  and the bone 🦴, while the families the intake had defaulted to the wrong glyphs join the map — the breast 🎀, the liver
  and the digestive organs 🩺, the cells 🧫, the skin 🩹, the uterus 🤰, the multi-organ sets 🧬, the head and neck 🗣️, the
  eye 👁️, and the vessels 🩸 — 113 legacy rows and 155 source records normalized, and the one anatomy name that carried
  an emoji inside it was cleaned.
- **The liver fibrosis citation's DOI** — the BibTeX block carried `10.1109/ACCESS.2023.3240000`; the verified DOI of
  "Classification of Liver Fibrosis From Heterogeneous Ultrasound Image" (Joo et al., IEEE Access, vol. 11, pp.
  9920-9930, 2023) is `10.1109/ACCESS.2023.3240216`, confirmed against IEEE Xplore, PubMed Central, dblp, and Scilit.

## [0.2.0] - 2026-12-18 — The Repository Redesign

The repository redesign: the catalog is rebuilt as a data-driven static application, the repository gains the full
governance and automation set, the documentation moves to ReadTheDocs, and every generated surface is kept fresh by CI.

### Added

- **The dataset explorer application** — the `Site/` tree replaces the hand-maintained HTML table with a fully static,
  tracker-free web application: faceted search across five groups (19 task types, 22 modalities, 27 anatomies, 6 class
  structures, 20 source hosts), a sortable table with toggleable columns, a responsive card grid, a command palette
  (`Ctrl+K`) with fuzzy scoring, skeleton loading with the 300 ms minimum hold, toasts, and an empty-state card with a
  recovery action.
- **The settings dialog** — 24 settings across six rail tabs (appearance, accessibility, table and data, behavior,
  shortcuts, about) with a flat search that switches to the owning tab, scrolls to the row, and ring-highlights it;
  every row renders through one shared row primitive; changes stay a draft until Apply; the preferences export, import,
  and reset from the About tab.
- **The theme system** — 12 medically styled interface themes (Clinical Light and Dark, Clinic Paper, Night Ward, Scrub
  Green, Radiology Dark, ICU Frost, Anesthesia, Telemetry Neon, Vitals Amber, Chart Paper, Ink Contrast — each carrying
  a medical accent ramp over its own light or dark surfaces) driven from one registry the picker, the quick menu, and
  the generated pages all read, with an explicit "Follow system" choice and no-flash pre-paint application.
- **The accessibility suite** — 12 stacking switches (text scaling 90–130%, high contrast, enhanced focus rings, reduce
  motion, reduce transparency, underline links, readable spacing, the hyperlegible font stack, muted colors, the
  color-blind-safe palette, 44px click targets, tabular number alignment, and screen-reader descriptions), applied
  before first paint and persisted per device.
- **The dataset detail pages** — 107 standalone pages generated from the Markdown sources by
  `scripts/BuildDatasetPages.py`, each with the breadcrumb trail, the metadata tables, the usage notes, the citation
  block with one-click copy, the print affordance, and its own structured data.
- **The embedded catalog data** — the catalog data ships both as `datasets.json` (for the fetch path) and as a
  script-tag `CatalogData.js` so the site also works when opened directly from the file system, where browsers block
  `fetch`; the application prefers the embedded copy and falls back to the fetch.
- **The PWA surface** — the installable manifest with maskable icon twins, the MS Tile configuration, and the offline
  service worker (network-first navigations, successful-responses-only caching) so a visited catalog works offline.
- **The SEO surface** — the canonical and Open Graph/Twitter identifier quintet, the JSON-LD blocks for the site and the
  author's verified profiles, the generated favicon suite from one `logo.svg`, the OG share card, `robots.txt`, and the
  generated `sitemap.xml` covering all 108 pages.
- **The exports** — the filtered catalog as CSV, JSON, or Markdown, the shareable URL that carries the full filter
  state, and the one-click BibTeX copy for the 100 datasets whose publishers provide a citation.
- **The GitHub configuration** — the Pages deploy workflow with its pre-upload validation gate and the service-worker
  cache stamp, the CI workflow with the governance, regeneration-freshness, and docs gates, the tag-gated Release
  workflow with the deterministic checksummed archive, the Stale tracker policy, the CodeQL analysis, Dependabot, the
  issue-intake forms, CODEOWNERS, and the OSSF `SECURITY-INSIGHTS.yml` posture file.
- **The governance set** — `CITATION.cff` (the machine-readable citation), `CHANGELOG.md`, `KNOWN-ISSUES.md`,
  `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `DISCLAIMER.md`, `IP_NOTICE.md`,
  `ATTRIBUTION.md`, `FEATURE-MATRIX.md`, the `LICENSE` (CC BY-NC 4.0 for the repository's own content), and
  `.env.example`.
- **The documentation set** — the Sphinx/MyST/Furo source under `docs/` with the getting-started guide, the catalog
  reference, the settings reference, the data model page, the accessibility page with its honest limits, icon-marked
  tables throughout, and the script-counted coverage figure with its counts sidecar; hosted on ReadTheDocs.
- **The generation and validation suite** — `scripts/ExtractDatasetCatalog.py` (the structured catalog data from the
  Markdown sources, reconciled against the committed legacy table), `scripts/BuildDatasetPages.py`,
  `scripts/MakeBrandAssets.py`, `scripts/MakeCoverageFigure.py` (regenerating the coverage figure and its counts sidecar
  whenever the catalog changes), `scripts/MakeSitemap.py`, `scripts/CheckSite.py`, `scripts/CheckRepo.py`,
  `scripts/BuildReleaseArchive.py`, and the one-command `scripts/RunAllChecks.py`.
- **The featured-projects promotion** — the author's companion research tools, promoted from the verified portfolio into
  the README, the documentation, and the site's About view.
- **The documentation badge suite** — ten locally generated SVG badges on the docs landing page (the catalog counts, the
  catalog date, the license, the toolchain), counted live from the catalog data and `CITATION.cff` by
  `scripts/MakeDocBadges.py` — no third-party badge service, no hand-typed numbers; CI regenerates the suite and fails
  on any drift.
- **The medical design language** — the catalog's default light and dark themes, the distribution ramp, and the
  documentation theme all carry the same medical palette (deep teal #0e7490 to clinical blue #2563eb); the five facet
  groups render as icon-marked cards with count pills instead of plain lists; the documentation tables get the tinted
  header band, zebra rows, and the accent underline; and the active theme in the quick menu carries a check marker with
  its `aria-pressed` state.
- **The coverage figure's layout rebuild** — the docs' coverage profile now keeps a written layout contract: the header
  (title + provenance line) lives in a strip the constrained layout engine reserves off the top of the canvas instead of
  floating over the panels, both header lines align exactly with the modality panel's label column (a measured two-pass
  draw, 0.0 px delta), the class legend owns its own gridspec row so it can never drift over the task panel, and the
  donut gained a real hole (wedge width 0.42) so the center total sits on white instead of on a colored wedge. The font
  floor rose to 8.8pt (from 8.2pt) — the docs column shows the figure at roughly half scale, so anything smaller renders
  illegible — with panel titles at 13pt, category ticks at 10pt, and the center total at 30pt.
  `scripts/AuditCoverageFigure.py` ships beside the generator and audits the figure programmatically: containment,
  header reservation and alignment, the legend slot, panel label bleed, the font floor, margin balance, and a non-blank
  render — all eight checks pass, and the audit doubles as the self-review for every future regeneration.
- **The dependency bumps (the open dependabot PRs)** — `actions/stale` moved v10 → v11 in `Stale.yml`, and the docs
  toolchain pin moved `sphinx==9.1.1` → `9.2.0` in `docs/requirements.txt`. The 9.1.1 warning-free build verification
  still stands (the requirements comment keeps its attribution); 9.2.0 itself is exercised by the CI docs job on
  GitHub's runners, whose PyPI carries it.
- **The CI dependency install** — the governance job now installs `pyyaml` (and `matplotlib` for the regeneration step)
  before running the checks, fixing the `[FAIL] PyYAML is required` failure on GitHub's current runner images; the
  regeneration step's inline install is folded into the same step.
- **The Pages deploy stamp, made robust** — the service-worker cache stamp now derives from the committed cache-name
  line itself and tolerates a stamped sha suffix, instead of expecting one hardcoded pattern. The old pattern never
  matched the committed cache-name line, so every deploy failed at "the service-worker cache stamp did not apply" and
  the live site kept serving the stale shell — which is also why the deployed dataset pages ignored the stored theme.
  With the stamp fixed, the next push publishes the current build, whose dataset pages inherit the theme, text size,
  density, and accessibility switches from the catalog both ways (verified: a theme picked in the catalog appears on the
  dataset page, and a theme picked on a dataset page appears back in the catalog).
- **The settings dialog redesign** — the duplicated hint text is gone (the switch's hidden helper span rendered a second
  visible copy of every hint; the input now carries a proper accessible name and description instead), the "These
  switches stack freely" intro became a callout note with clear space below it, the switch rows gained breathing room,
  and the hint lines now use the full row width instead of hard-wrapping mid-sentence.
- **The 15-rows default, enforced** — a stored rows-per-page value from an earlier build (like the old default of 10)
  now migrates back to the schema default on load, so the table truly opens with 15 rows; the same validation guards
  every select setting against stale or imported junk values.
- **The table's # column** — the row numbers are right-aligned and locked to one line, so values like 10 or 100 never
  wrap digit-per-line when the columns get tight.
- **The export menu** — the popover sizes to its content instead of a fixed width, so every option reads on one line.
- **The table and empty-state margins** — the "No datasets match the current filters" card sits a clear margin below the
  toolbar, and the table card carries bottom margin before the page footer.
- **The screen-reader switch, made real** — with the switch on, the table's dataset links announce the row's anatomy and
  modality alongside the name, giving the toggle a genuine effect it previously only faked.
- **The rewritten settings tooltips** — every hint in the settings now reads as a plain-language description of what the
  option does and what you get ("Show the small emoji icons (anatomy, modality, format) beside the labels — off gives a
  plain, text-only look"), replacing the mechanical "Toggles the…" phrasing on all 23 options.
- **The history-based back link** — returning from a dataset page to the catalog now goes back through the browser
  history (the earlier tab, exactly as it was left: the same filters, search, sort, page, and scroll position) whenever
  the visit came from the catalog, with the state-carrying link kept as the fallback for fresh visits.
- **The command palette search** — the palette's input row became the premium treatment: a two-tone header, a circular
  accent search icon that grows on focus, a larger input with a soft placeholder, and an accent underline while typing.
- **The centered stat cards** — the five overview cards (Datasets, Modalities, Anatomies, Task Types, Source Host) now
  sit as a tidy, centered row of equal-width cards instead of stretching to the grid's edges.
- **The empty-state spacing** — the "No datasets match the current filters" card sits a clear margin below the toolbar.
- **The coffee chip shine** — hovering the support chip now sweeps a light shine across it, alongside the gradient
  shift, the lift, and the tipping cup.
- **The redesigned toolbar** — the flat wrapping strip became two organized rows: the search field with the segmented
  table/cards toggle on top, and grouped labeled controls below ("Sort", "Rows", the columns and export menus, and the
  result count with the clear action), each cluster boxed as one coherent control group.
- **The full-width table** — the catalog grid widened to 1680px with the sidebar beside it, the table typography
  tightened, and long values (URLs, compound words) may now break inside cells, so every default column is fully
  visible; below 1360px the sidebar stacks so the table never starves into an internal scrollbar.
- **The 15-row default pagination** — the page-size choices became 15, 25, 50, 100, and All, with 15 rows as the shipped
  default.
- **The redesigned settings switches** — every toggle in the settings grew into a premium switch (54×30px, gradient
  track when on, inset shadow when off, a spring-eased thumb, a hover glow, and the focus ring), replacing the flat gray
  pill.
- **The medical theme re-skins** — all eight carried themes now wear medical surfaces, not just medical accents:
  Clinical Dark's deep navy-teal, Clinic Paper's warm chart paper with the rose-into-teal ECG gradient, Night Ward's
  ward-night teal, Scrub Green's scrub-green surfaces, Radiology Dark's x-ray blue-black, Anesthesia's violet sedation,
  Telemetry Neon's monitor black, and Vitals Amber's amber bedside monitor — every one of the 12 themes verified at WCAG
  AA contrast (4.5:1 body text, ≥4:1 secondary) against its own surfaces.
- **The footer navigation** — the footer's "About the project" and catalog links now switch the in-page view like the
  header nav (they were inert anchors before).
- **The markdown pipeline** — the source files carried 498 hard-wrapped continuation lines that broke mid-sentence on
  GitHub and split publications across paragraphs on the generated pages; all 97 files were reflowed, and the page
  renderer now treats single newlines as soft wraps, folds continuations into their list items, renders the `---`
  dividers as real thematic breaks instead of literal text, renders the literal `<br>` separators inside table cells as
  real breaks, and renders `*italics*` (journal names) as `<em>` instead of raw asterisks.
- **The back-link state restore** — returning from a dataset page to the catalog now restores the visitor's filters,
  search, sort, and page: the catalog remembers its live URL state and the dataset pages carry it onto their back links.
- **The search field** — a taller pill-shaped field with a circular accent icon, the medical focus ring, a lifted focus
  glow, and the `/` keyboard-hint chip.
- **The coffee chip hover** — the support chip now shifts its amber gradient, lifts, deepens its glow, and tips the
  coffee cup with a small animation.
- **The filter sidebar** — the five facet groups moved from a stacked strip above the table into a sticky sidebar that
  rides beside it (292px column, measured sticky offset under the sticky toolbar via a ResizeObserver, internal
  scrolling for the long columns, and a clean stack under 1080px) — the active filters stay in view while the table
  scrolls.
- **The Google tag** — the GTM-TGT3ZSX2 container is installed on every page (the catalog, the 107 dataset pages, and
  the 404) immediately after the `<head>` element, with the strict CSP extended to allowlist the Google domains and the
  inline `dataLayer` stub pinned by its exact sha256 hash; a new site-gate check verifies the tag's presence, placement,
  and hash on every page, and the service worker's cache was rotated so deployed visitors refetch the new build.
- **The hover language** — hyperlinks and dataset names no longer gain an underline on hover; they gain the soft accent
  tint pill (a 10% accent background with rounded corners) instead, keeping the accessibility "Underline links" switch
  as the opt-in for permanent underlines.
- **The search field** — a taller field with a 1.5px border, the medical focus ring through `:focus-within`, an
  accent-tinted icon on focus, and a `/` keyboard-hint chip that shows only while the field is empty.
- **The settings hints** — every setting's hint renders as a designed description line (blocked, line-height 1.5, 52ch
  measure) under the row's name, with hover and focus-within row tints.
- **The quick theme menu** — rebuilt as a two-column grid of medical swatch cards (full-width 26px swatch bars, names
  centered, the active theme carrying an accent check badge), with the "Follow system" row as a single full-width card.
- **The support chip** — the Buy Me a Coffee link became a warm amber-to-orange call-to-action with a lift-and-glow
  hover.
- **The coverage profile figure** — the documentation figure was upgraded from two top-ten slices to a three-panel
  print-quality profile (2680×1760): the full 22-value modality distribution and the full 19-value task-type
  distribution as ranked bars on the teal-to-blue ramp with count-and-share labels and alternating row bands, plus the
  class-structure donut with the 107-dataset total in its center — every value still counted from the data and verified
  by the sidecar gate.

### Changed

- **The site architecture** — the catalog data moved from 107 hand-written HTML table rows into one generated data file
  the application renders, so a dataset edit is a Markdown edit plus one script run instead of an HTML edit per surface.
- **The deployment** — the site moved from a Jekyll-processed `docs/` folder to the validated `Site/` tree deployed
  through the official Pages actions, keeping the same URL.
- **The dataset URLs** — every dataset page moved from the Jekyll-rendered `datasets/<name>` addresses to the generated
  `Datasets/<Slug>.html` addresses with the shared site shell.
- **The task taxonomy** — the dataset tasks moved from free-text labels into 19 canonical facet values (for example "🎭
  Semantic Segmentation" and "Segmentation" unify into `Segmentation`), with the raw source text preserved on every
  record.

### Fixed

- **The catalog now opens directly from the file system** — the original redesign failed to load when `Site/index.html`
  was opened as a `file://` address, because browsers block `fetch` on the file protocol; the catalog data now ships as
  a script-tag payload the application reads before ever fetching, and the error state names the recovery path.
- **The theme picker popover** — every header popover (the theme menu, the column menu, the export menu) positioned
  itself with inline style attributes the content security policy blocks, so on the deployed site they rendered
  unanchored and unstyled, and the 13-theme list clipped inside its fixed height; the popovers now position through
  stylesheet classes with scrollable, fully visible menus.
- **Inline style and handler hygiene** — all 20 inline style attributes and the retry button's inline `onclick` handler
  were removed across the application, the generated pages, and the JavaScript renderers; dynamic colors (the
  distribution chart segments, the theme swatches) now apply through the CSS object model, which the policy permits; the
  site gate rejects any future inline style or handler so the fix cannot regress.
- **The theme and settings persistence in restricted contexts** — browsers that block `localStorage` (some file-system
  and private contexts) threw on save, breaking the theme picker and the settings Apply; every storage access is now
  guarded and degrades to the in-memory defaults instead of failing.
- **The about view's card spacing** — the stacked cards in the About view carried no vertical margins because the
  spacing rule lived on the outer wrapper instead of the content column; the content column now applies its own rhythm.
- **Two broken dataset links on the legacy site** — the legacy catalog table linked the CBCT liver and the rare
  neurological diseases entries to page names that never existed in the Jekyll tree; the reconciliation maps both to
  their real sources and the site gate now verifies catalog/page parity.
- **One mixed-content source link** — the CRC_DX dataset's associated-resource link pointed to
  `http://www.andrewjanowczyk.com/…`; it now uses https, and the site gate rejects any future http reference.
- **The header overflow on narrow screens** — the brand's no-wrap text pushed the header actions off the 375px viewport;
  the brand now shrinks and wraps, and the page carries zero horizontal scrolling at every width.

### Housekeeping

- The superseded `Draft/` working folder (the v0 README, the initial split script, and the draft index) was removed; the
  dataset Markdown sources moved to `Dataset Sources/` and now feed the page generator.
- The Jekyll configuration (`docs/_config.yml`, the Cayman-theme stylesheet, and the hand-maintained `docs/index.html`)
  was removed with the deployment change; the `docs/` directory now holds the Sphinx documentation source.
- The legacy `docs/datasets/` Markdown sources moved to `Dataset Sources/`; the reconciliation data the extractor needs
  ships as `scripts/LegacyCatalogTable.json` so the data file regenerates from the repository tree alone.

## [0.1.0] - 2026-10-07 — The Original Catalog

The original publication: the curated dataset catalog as a Jekyll site on GitHub Pages.

### Added

- The curated catalog of 107 medical imaging and clinical dataset entries — each researched, verified, and documented
  with its anatomy, modality, supported tasks, class structure, image sizes, data format, demographics, train/test
  split, composition totals, usage notes, usage considerations, a suggested preprocessing pipeline, and the publisher's
  citation.
- The dataset detail pages — 107 Jekyll-rendered Markdown pages under `docs/datasets/`, published on GitHub Pages with
  the Cayman theme.
- The catalog index — `docs/index.html`, a hand-maintained table of all 107 entries (with a DataTables layer from CDNs)
  offering search, column sorting, print, copy-source-link actions, a light/dark toggle, and quick-filter badge links.
- The summary README — the repository's front page with the task, modality, and condition badge taxonomy, the summary
  table, the dataset links, and the license and ethical-use section.
