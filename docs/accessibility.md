# Accessibility

```{admonition} TL;DR
:class: tip
What the catalog's accessibility suite does, how it is applied, and where its limits are — the suite's rule is to claim in these pages exactly what the code enforces, and to name the boundaries before a reader invests.
```

## ♿ The Suite

The twelve switches live in Settings → Accessibility (the ⚙️ button). Every switch applies instantly after saving,
persists across visits, applies **before the first paint on every page** (the catalog, the dataset pages, and the 404),
and stacks freely with the others.

| The switch                    | What it does                                                                                                         |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------|
| ⬛ High contrast              | Stronger borders and darker text across the whole interface.                                                         |
| 🎯 Enhanced focus outline     | A thicker, offset focus ring on every interactive element for keyboard navigation.                                   |
| 🦋 Reduce motion              | Disables animations and transitions; the OS `prefers-reduced-motion` preference is honored regardless of the switch. |
| 🪟 Reduce transparency        | Renders every translucent surface (the sticky header, the chips, the dialogs) solid.                                 |
| 🔗 Underline links            | Adds a clear underline to every hyperlink.                                                                           |
| 📖 Readable spacing           | Relaxes line height and word spacing for easier reading.                                                             |
| 🔤 Dyslexia-friendly font     | Switches to a hyperlegible font stack with wider letter and word spacing — see the honest limits below.              |
| 🎨 Mute colors                | Desaturates every surface for a calmer palette.                                                                      |
| 👁️ Color-blind safe palette   | Swaps the red/green status colors for a blue/orange-safe pair.                                                       |
| 🖱️ Large click targets        | Grows every interactive control to at least 44 pixels.                                                               |
| 🔢 Aligned numbers            | Aligns numeric columns with tabular figures so counts compare visually.                                              |
| 🔊 Screen reader descriptions | Adds extra helper descriptions to the interactive controls for assistive technology.                                 |

## ⌨️ The Keyboard-First Rules

| The rule                                   | Where it applies                                                                                                                                                                                                                                     |
|--------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🚪 Every popup closes the same three ways  | `Esc`, one outside click, and a visible close affordance — the palette, the settings dialog, the detail modal, the theme menu, and the column and export menus all follow it, and `Esc` re-focuses the trigger so keyboard users are never stranded. |
| ↕️ Roving arrow keys in menus               | The theme menu's choices move with ↑/↓ including wraparound; the palette's results move with ↑/↓; the first item is focused the moment the panel opens.                                                                                              |
| ⌨️ The table header sorts from the keyboard | A focused header answers `Enter` and `Space`, and the active column reports its direction through `aria-sort`.                                                                                                                                       |
| 🏷️ `aria-label` on every icon-only control | Every icon button in the header, the rows, and the modals carries its descriptive label.                                                                                                                                                             |
| 🧱 Plain semantics over invented roles     | The facet chips are `aria-pressed` buttons, the palette results are a `listbox` with `aria-selected` options, the dialogs are `role="dialog"` with `aria-modal` — no role is claimed without its full contract.                                      |
| 🦴 The skeleton announces itself           | Loading skeletons carry `role="status"` so the loading state is announced once, not per frame.                                                                                                                                                       |
| 🔙 Focus is restored on dismissal          | Closing a dialog, a modal, or the palette returns the focus to the element that opened it.                                                                                                                                                           |

## ⚠️ The Honest Limits

| The boundary                                                                                                                                                                                                                   | The mitigation                                                                                                                                     |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| The dyslexia-friendly font is a **stack**, not a bundled webfont — users who have Atkinson Hyperlegible installed get it automatically; everyone else gets the clean system fallback.                                          | Bundling a font file would add a license and a download cost to every visitor; the stack is the honest implementation until a licensed file ships. |
| The `Mute colors` switch desaturates via a CSS filter on the page root; on some browsers, filter layers can slightly blur text rendering.                                                                                      | Toggle it off if the text weight matters more than the muted palette for your session.                                                             |
| The screen-reader descriptions switch adds helper descriptions to the catalog's own controls; it cannot add descriptions to the external dataset pages' content.                                                               | The dataset pages' tables carry `scope` attributes on their headers for standard table navigation.                                                 |
| The 18 themes and the accessibility switches compose, but a theme with intrinsically low contrast (by design, for example Telemetry Neon's neon cyan on near-black) will stay low-contrast until **High contrast** is enabled. | High contrast overrides border and text strength on every theme.                                                                                   |
| The modality of the detail dialog is enforced through focus management in the application, not a native `<dialog>` element, so screen readers that ignore `role="dialog"` will read the page behind it.                        | The dialog's title carries `aria-labelledby` and the modal content is a single focusable region for the standard tab order.                        |

If you use the suite and hit a boundary this page does not name, that is a defect — open
a [site issue](https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues/new?template=SiteIssue.yml)
and the page will be corrected alongside the fix.
