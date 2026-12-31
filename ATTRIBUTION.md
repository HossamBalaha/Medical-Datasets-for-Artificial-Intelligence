# Attribution

How this repository credits the works it builds on. Every row was written from this project's own facts — the dependency
inventory of the tree itself — following the method below, never from a sample attribution.

## The Method

1. **The repository's own inventory** — this project ships zero runtime package dependencies: the site is plain HTML,
   CSS, and JavaScript with no frameworks, no CDNs, and no imported libraries; the scripts use the Python standard
   library plus the two toolchain packages below.
2. **The build-time toolchain** — the generators and gates that run during development and CI, listed from their
   installed versions.
3. **The referenced works** — the standards, specifications, and services the site implements, credited as
   documentation, not as bundled code.

## The Runtime Dependencies

| The work | The form it takes here                                                                                                     | The license of the original |
|----------|----------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| None     | The catalog loads no third-party scripts, styles, fonts, or trackers — the Performance and security posture depends on it. | —                           |

## The Build-Time Toolchain

| The work                                                                  | The version pinned in this delivery                                                                                              | Used for                                                                       | The license                         |
|---------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------|
| [Python](https://www.python.org/)                                         | 3.12 (CI)                                                                                                                        | The generation and validation scripts.                                         | PSF License Agreement               |
| [Sphinx](https://www.sphinx-doc.org/)                                     | 9.1.1 (`docs/requirements.txt`)                                                                                                  | The documentation build.                                                       | BSD-2-Clause                        |
| [Furo](https://github.com/pradyunsg/furo)                                 | 2025.12.19                                                                                                                       | The documentation theme.                                                       | MIT                                 |
| [MyST Parser](https://github.com/executablebooks/MyST-Parser)             | 5.2.0                                                                                                                            | The Markdown documentation source.                                             | MIT                                 |
| [sphinxcontrib-mermaid](https://github.com/mgaitan/sphinxcontrib-mermaid) | 2.1.1                                                                                                                            | The rendered documentation diagrams.                                           | BSD-2-Clause                        |
| [PyYAML](https://pyyaml.org/)                                             | the CI runner's system package                                                                                                   | The workflow validation in `CheckRepo.py`.                                     | MIT                                 |
| [Pillow](https://python-pillow.org/)                                      | 11.3.0 (development only)                                                                                                        | The favicon suite, the OG card, and the QR generation in `MakeBrandAssets.py`. | MIT-CMU                             |
| [cairosvg](https://cairosvg.org/)                                         | 2.8.2 (development only)                                                                                                         | The logo rasterization in `MakeBrandAssets.py`.                                | LGPL-3.0                            |
| [qrcode](https://github.com/linearport/qrcode)                            | 8.2 (development only)                                                                                                           | The support QR in `MakeBrandAssets.py`.                                        | BSD-3-Clause                        |
| [Matplotlib](https://matplotlib.org/)                                     | 3.9.2 (development only)                                                                                                         | The coverage figure in `MakeCoverageFigure.py`.                                | Matplotlib license (BSD-compatible) |
| [GitHub Actions](https://github.com/features/actions)                     | checkout@v7, setup-python@v7, configure-pages@v6, upload-pages-artifact@v5, deploy-pages@v5, gh-release@v3, stale@v10, codeql@v4 | The CI and deployment workflows.                                               | The actions' own licenses           |

## The Referenced Standards and Services

| The work                                                                                     | How it is referenced                                                                                                                                |
|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| [Schema.org](https://schema.org/) structured data                                            | The site's JSON-LD blocks implement its `WebSite`, `Person`, `BreadcrumbList`, and `Dataset` types, serialized under its CC0 terms.                 |
| [Creative Commons CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)             | This repository's own license, quoted from the canonical text.                                                                                      |
| [Keep a Changelog](https://keepachangelog.com/)                                              | The changelog's structure follows its format, referenced under CC BY 4.0.                                                                           |
| [Contributor Covenant 2.1](https://www.contributorcovenant.org/version/2/1/code_of_conduct/) | The code of conduct adapts its standard text (CC BY 4.0).                                                                                           |
| The dataset publishers                                                                       | Every dataset page names its publisher, links its authoritative source, and carries its citation block — the full list lives in the catalog itself. |

## The Incident This Page Exists For

Governance files are the classic contamination trap: a finished attribution copied from an unrelated project ships
another product's name and license story. This page was written from this tree's own inventory, and the CI governance
check scans the tree for placeholder and foreign-product text so a copied attribution cannot land.
