# Security Policy

## Supported Builds

The project publishes one continuously maintained catalog — there are no version
lines to support or retire.

| Build                                              | Supported                                                                                                                       |
|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| The current `main` branch and its Pages deployment | ✅ Yes — the only build that receives fixes.                                                                                    |
| Any previously downloaded copy                     | ⚠️ No — pull the latest copy; the site's footer license line and `CITATION.cff`'s `date-released` identify the current catalog. |

## Reporting a Vulnerability

**Do not open a public issue for a security concern.** Report it privately by email to **h3ossam@gmail.com**, with
"Security — Medical AI Datasets" in the subject line.

| What to include                | Why                                                         |
|--------------------------------|-------------------------------------------------------------|
| The affected file or page      | A path or URL pins the report to the surface.               |
| The steps or the crafted input | Reproduction detail is the cheapest triage filter there is. |
| The impact you see             | What an attacker would gain.                                |

You will receive an acknowledgment within a week. When a fix ships, the changelog credits the report (unless you prefer
it anonymous).

## The Security Surface

The catalog is a fully static site — no server, no database, no cookies, no user accounts, no tracking. The protections
the code enforces:

| Mechanism                   | Where                               | What it does                                                                                                                                                                                                                    |
|-----------------------------|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Content Security Policy     | Every page's `<head>`               | `default-src 'none'; script-src 'self'; style-src 'self'` — inline script execution and external code are blocked; the 404 page allows only its inline styles because an error page must render when everything else is broken. |
| Frame-buster                | Every page's `<head>`               | Refuses clickjacking embeddings before first paint.                                                                                                                                                                             |
| Output escaping             | The catalog renderer                | Every dataset value is HTML-entity encoded before interpolation — the dataset metadata cannot inject markup.                                                                                                                    |
| `rel="noopener noreferrer"` | Every external link                 | No `window.opener` leakage to external destinations.                                                                                                                                                                            |
| No secrets in the tree      | Enforced by the CI governance check | The repository carries no tokens or credentials; the only client storage is the visitor's own preference object in `localStorage`.                                                                                              |
| Dependency review           | Dependabot + CodeQL                 | The Actions pins and the documentation toolchain are reviewed weekly; the code is scanned weekly and on every pull request.                                                                                                     |
