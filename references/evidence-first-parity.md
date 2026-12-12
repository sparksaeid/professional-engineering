# Evidence-first parity work (black-box references)

Use when replicating a reference product whose behavior must be observed (legacy app, vendor
plugin, trading EA, closed binary). The failure mode this prevents: an agent guesses textbook
implementations, writes tests against its own guesses, marks everything done, and tags a release
while its own status documents quietly disagree.

- **Freeze the environment first:** build/version, screen/DPI/window layout, profile/template,
  inputs preset (hashed), market/system state. Record it in every capture manifest; a change
  aborts comparability.
- **Capture before coding:** for each control/tool, baseline capture -> one action -> capture ->
  undo -> capture. Include failure modes (rejected orders, network down, empty data, closed
  market) as first-class evidence; clones must reproduce failures and messages, not only happy
  paths.
- **Keep machine-readable fixtures:** object/state dumps (names, types, coordinates, colors,
  texts, tooltips), input data series, and screenshots. Convert dumps to golden fixtures the
  implementation is diffed against within recorded tolerances.
- **One variable at a time, verified:** after each synthetic/UI action, confirm the intended
  state change from an independent observation (dump diff, screenshot, log line) before the next
  action. If the effect is absent, retry with longer holds/waits and re-verify; never assume a
  click worked. Verify the foreground window/process before every batch — clicks into the wrong
  window are a real hazard.
- **Anti-fabrication:** if the evidence does not determine a rule, it is `OPEN`. Implementing the
  standard/textbook version of an unobserved feature and calling it parity is fabrication, even
  if your own tests pass.
- **No self-certification:** parity/release acceptance needs a fixture diff or a verifier who is
  not the implementer. Self-authored tests prove internal consistency only.
- **Live/financial safety:** explicit control allowlist, owner presence/authorization per
  session, smallest test sizes, cleanup after every test (cancel/close everything you opened),
  and count verification (positions/orders/files) before and after. External activity on shared
  accounts pauses automation; never touch other owners' objects (e.g. magic 0) to make a test
  pass.
- **Redact before sharing:** raw dumps can contain account ids, ticket history and
  license-adjacent text. Strip those rows/fields, skip screenshots with private text, and
  grep-verify the shared copy before sending it to any external model or service.
- **Keyboard/layout hazard:** synthetic typing follows the active keyboard layout and can garble
  identifiers (observed: a Persian layout corrupting a preset filename). Prefer clipboard paste;
  verify typed values by screenshot/read-back before applying.

## Parity acceptance checklist

- [ ] Environment frozen and recorded in every capture manifest.
- [ ] Baseline, action, undo captures exist for each in-scope behavior, including failure modes.
- [ ] Golden fixtures are machine-readable and stored with their capture manifest.
- [ ] A fixture-diff script exists, runs in CI, and records tolerances.
- [ ] Every unobserved rule is an `OPEN` item that blocks the affected feature and any release claiming it.
- [ ] Verification was done by a diff or a verifier who is not the implementer.
- [ ] State file, board, README, changelog and tags agree on release status.
- [ ] Shared evidence was redacted and grep-verified.
