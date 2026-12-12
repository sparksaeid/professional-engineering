# UI/UX and the design gate

Use for any user-facing product. Quality of interface is a requirement with acceptance criteria, not a finishing touch. Decide the visual identity **in the spec** so executors do not improvise it.

## 1. Decide identity and tokens first

Record in the spec (and generate from) one token source:

- Brand: name, tone, mark/wordmark spec, where the accent color may and may not appear.
- Color tokens for every theme: background, surfaces (3-4 steps), border, text (3 levels), accent, accent tint, semantic positive/negative/warning/info, chart palette, color-blind-safe alternative. Give hex values; state contrast targets.
- Typography: families (including every script the product supports), scale with size/line-height/weight, tabular numerals for figures.
- Spacing scale, radii, elevation, z-index, breakpoints/safe areas.
- Motion tokens: easings, durations, spring parameters, stagger, reduced-motion behavior.
- Iconography: one set, stroke and size rules.

Semantic colors (profit/loss, success/error) are reserved for their meaning; do not reuse them as decoration.

## 2. Component and state discipline

- Build primitives once (button, input, list row, card, sheet/modal, toast, chip, skeleton, empty state, banner, chart container, form renderer) with documented variants and states.
- Every data-bearing view defines **loading (skeleton shaped like content), empty (guidance + one clear action), error (recoverable), offline/stale, and permission states**.
- Schema-driven forms where configuration varies by entity so new options need no new UI code.
- Dangerous actions use confirmation proportional to risk (hold-to-confirm, typed confirmation) and are reversible where possible.

## 3. Motion and feedback

- Animate to explain state change or hierarchy, not to decorate. Typical ranges: micro 100-200 ms, transitions 250-350 ms; springs for sheets and drags.
- Numbers that change (balances, counts) transition smoothly and flash a semantic cue; never rely on color alone (use sign/icon too).
- Respect reduced-motion preferences; animations never block input; target stable 60 fps on mid-range devices.
- Use platform haptics sparingly: success, warning, error, selection.

## 4. Accessibility

- Contrast AA at minimum; touch targets >= 44 px; visible focus; logical focus order; labels for every control and chart (text alternative or data table).
- Support dynamic text sizing without clipping; do not convey meaning by color alone.
- Test with keyboard and a screen reader for the key flows.

## 5. Internationalization and RTL

- No hard-coded user-facing strings; namespaced keys; CI checks key parity and placeholders across locales; handle plurals and number/date/currency formatting by locale.
- Use logical CSS properties (`margin-inline-start`, etc.), mirror direction-implying icons, keep numerals/prices/LTR fragments isolated inside RTL text (bidi isolation), test every screen in each direction.
- Fonts for each script are self-hosted when the product must work offline or with strict CSP.
- Translations are written for natural meaning, reviewed by a fluent speaker; keep terminology consistent via a glossary.

## 6. Performance budgets

State and enforce budgets: first meaningful render on a stated network, initial JS size, route-level code splitting, lazy-loaded heavy libraries (charts), image formats and sizes. Measure in CI where practical.

## 7. Copy and content

Short, concrete, human sentences; explain jargon on first use; error messages say what happened and what to do; no placeholder text in shipped UI; consistent tone across locales.

## 8. The design gate (before any feature screen)

1. Implement tokens, primitives, states, motion and accessibility utilities.
2. Provide a `/design` showcase route rendering every component and state in each theme x locale x direction.
3. Capture screenshots into `docs/design/` and review against the anti-slop checklist.
4. Fix findings. Only then build feature screens. A screen built earlier is rework, not speed.

## Anti-slop checklist

- [ ] Spacing follows the scale; alignment is consistent.
- [ ] One accent; semantic colors only for their meaning; no default component-library look.
- [ ] Figures use tabular numerals and consistent decimals; units/currency always shown.
- [ ] Every list/card/form has loading, empty, error states.
- [ ] Motion is purposeful and within the token ranges; reduced-motion honored.
- [ ] Icons consistent in style and weight; no emoji used as icons.
- [ ] No placeholder or fake text; copy reviewed in every locale.
- [ ] Verified at the smallest and largest supported widths, in every direction and theme.
- [ ] Contrast and focus verified; touch targets sized.

## UI definition of done

Acceptance met; tests (component + smoke) pass; screenshots captured for each theme x locale; i18n parity passes; accessibility checks pass; budgets met; copy reviewed.
