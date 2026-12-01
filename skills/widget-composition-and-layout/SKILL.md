---
name: widget-composition-and-layout
description: Use when building, polishing or redesigning a screen, tile, form or shared Custom* widget (UI changes start as was/wordt mockups), touching padding, margins, gutters, spacing or text styles, importing material_ui / cupertino_ui, adding to lib/presentation/common, or designing a wizard.
---

# Widget composition and layout

## Layers and reuse (read first)

```
feature widget (lib/presentation/<feature>/)  →  Custom<Widget> (lib/presentation/common/)  →  Material / Cupertino / SDK
```

**Only `Custom*` widgets talk to Material/Cupertino.** A feature widget imports
`package:flutter/widgets.dart` and `common.dart` (which re-exports `Icons` / `IconData`), and its
build method is an implementation of one or more `Custom*` widgets. When the SDK changes, only
the common layer moves; and every piece of UI the app shows is a common widget with a gallery
test, so the UI stays testable instead of growing wild.

Before you build any UI, in this order:

1. **Look in `lib/presentation/common/` (and its gallery test) for a widget that does it.** Use it.
2. **One does it nearly?** Ask the owner whether to extend that widget (a parameter, a slot).
   Do not copy its styling into a feature widget.
3. **Nothing fits?** Ask the owner whether to add a new `Custom*` widget. Only after a yes: build
   it in common (named `Custom<What>`, never after a look or brand), add it to the gallery test,
   then build the feature widget on top of it by importing it.
4. **Need a function to render something** (a due text, a colour, a label)? Look in
   `lib/extensions/` first; add an extension method on the model there if none exists. No helper
   functions above a widget; only navigation entry points (`Future`/`void` `showX`, `openX`) may
   be top-level.
5. **Style within common's bounds.** Text is the common text widget with a role and a tone
   (e.g. `CustomText('…', role: title, tone: muted)`), never a `TextStyle`, `textTheme`, size or
   weight of its own; condensed capitals and figures are the common heading / figure widgets.
   **Few font sizes, used everywhere.** The common text roles are the app's whole type scale (a
   handful of fixed sizes); pick the nearest role, never a size of its own, and don't add a role
   or a "large" variant of a widget to make one card stand out. Cards of the same kind (a quest,
   a challenge, a task tile) share sizes; emphasis comes from colour, weight or placement. A
   growing set of sizes makes the app read like a tabloid.
   Spacing is a token from the app's scale (e.g. `AppSize.space16`), never a bare number. A button
   is the common button with a variant, a size and at most a palette accent — never a colour,
   shape, padding or text style of its own; a screen with its own palette sets it once in a scope. A role,
   tone or step that's missing: ask the owner to extend common.
6. **One widget (one build method) per file**, public, named after the file — no private
   `_Row` / `_Dots` next to the main widget: those are their own files, importable and testable.

Existing code that predates these rules sits in the repo's baseline; convert a file when you
touch it, then drop it from the baseline.

## UI changes start as a was/wordt proposal

A visible change to an existing screen (polish, redesign, a review finding) starts with
mockups, not with Flutter code. The owner chooses from a picture; code comes after the choice.

1. **One board page per topic** in the app's mockup folder (e.g. `design/mockups/<topic>/`).
   Per screen: a heading, one paragraph that says what changes and why, then side by side
   **Was** — the current screenshot from the journey/integration run as an `<img>`, labelled
   with its capture date — and **Wordt** — the proposal as a live HTML screen in an `<iframe>`,
   one file per screen. Both at the size of the device the screenshots come from, one CSS pixel
   per point (a 1320×2868 capture is a 440×956 phone): a capture squeezed into a smaller frame
   looks soft and smaller than the proposal next to it. Show the lossless PNG from the capture,
   not a compressed JPG copy: small text turns blocky. More than one option: one Wordt column
   each, the advised one marked. Draw the proposal in the app's own look (its fonts, colours,
   radii, components), with the real copy, at the real size.
2. **Serve it with a mockserve**: a static server in its own terminal
   (`python3 -m http.server <port> --bind 127.0.0.1`) on a folder that holds only symlinks to
   what the boards load (the mockups, the screenshots), so they keep their repo paths and the
   owner opens one URL. Never the repo root: it holds credentials (`.env`, signing keys, service
   accounts), and a local server is readable through DNS rebinding. Stop it when the topic is
   decided.
3. **Check the screenshot is current** before judging it: its capture date is in git
   (`git log -1 -- <file>`), not in its mtime. A stale one is recaptured first; a proposal
   against an old screen fixes what may already be fixed.
4. **The owner picks per screen.** Build only what was picked, from the existing `Custom*`
   widgets (see *Layers and reuse*): a proposal that needs a widget common does not have, or a
   change to one, goes to the owner as a proposal first. Record a rejected proposal's reason
   where the next reviewer will see it.
5. **After the Flutter change, check it twice before calling it done.** Recapture the screenshot
   (it is the next Was) and put it next to the chosen Wordt: name every visible difference and
   fix it or say why it stays. Then review the diff tersely, one line per finding
   (`path:line: severity: problem. fix.`), with reuse as a finding of its own: styling copied
   into a feature widget, a near-duplicate of a common widget, a bare Material widget.

Why: a proposal next to the real screen settles taste in one look, and Flutter code written
before that choice gets rewritten.

## Non-negotiable rules

1. **Widgets render; state lives elsewhere.** `HookWidget` + `useMemoized` / `useEffect` /
   `useComputed` / `SignalBuilder`. No Firestore, no business logic, no inline copy (slang).
2. **Material/Cupertino via the decoupled packages** (apps that migrated):
   `package:material_ui/material_ui.dart` and `package:cupertino_ui/cupertino_ui.dart`,
   never `package:flutter/material.dart` / `cupertino.dart` — they define *different types*
   and mixing them is a compile error at the boundary. `flutter_hooks`' `useTabController`
   returns the legacy type: use `useTabControllerUi`. Localization delegates come from
   `material_ui`. Do **not** wrap the app in `MaterialUiCompatibilityBridge` (it changes the
   ambient `IconTheme` and `IconButton.filled` goes black). Non-widget code imports
   `package:flutter/widgets.dart`.
3. **Reusable widgets carry no default outer margin** — the parent owns vertical rhythm
   (`Column(spacing:)`, gap widgets, or an explicit `margin:` at the call site). Hidden
   default margins make every gap an invisible sum that breaks on the next UI change.
4. **The page gutter is applied exactly once, structurally.** `PageBody` applies it and
   wraps its child in `GutterScope.applied`; a widget that wants a gutter asks
   `GutterScope.horizontalOf(context)` / `paddingOf(context)`, which returns 0 inside an
   already-inset subtree. Never hardcode the gutter; code that must, calls
   `GutterScope.debugAssertNotApplied(context, 'Widget')`. (A doubled gutter looks plausible
   until two screens are compared.)
5. **Extract widget classes, not `_buildX()` methods** — classes get `const`, their own
   rebuild scope and a name in the inspector.
6. **Model-driven tiles follow the tile blueprint:** `useMemoized` create →
   `useEffect` dispose → `useComputed` view model → `SignalBuilder` render; a tile that only formats
   an already-loaded model stays a plain widget.
7. **Shared widgets are named `Custom*`** and live in `lib/presentation/common/`; a new one
   is added to the gallery test in the same change (a coverage test fails otherwise).
8. **UI enums render through `EnumItem`** (`title`, `iconData`, `color`), never a
   widget-local switch.
9. **Vertical rhythm through `CustomSpacedColumn` / `spacedListChildren`**, on a fixed
   scale (16 between sections, 8 / 12 inside). They skip the gap around a child that
   renders nothing, so a hidden section never leaves a double gap. Pinned by a
   vertical-spacing test.
10. **Several choices that make the screen scroll → a wizard, as the first proposal.** A
    form, check-in, journal, intake or completion where the person makes more than one
    choice and the whole does not fit on one phone screen is presented as a wizard: one
    section per screen, the progress on top (one segment per step plus "step 2 of 4 ·
    name", never labelled pills, they run out of room), an overview before when it can be
    left halfway, a summary with Edit per section after. Each step saves a draft where the
    data allows it, the wizard says so ("draft saved · 10:21") and the action that opens it
    shows the task as in progress, not done, until Done. Presets before free text. The
    behaviour comes from the shared wizard state (`step_kit` `WizardState`: required steps
    checked live, skip, save per step, resume, jumps); the app only draws it, with the
    header on its tab's floor. A long single page is the exception, argued in the change,
    for screens that are read rather than filled in.

## Definition of done

- [ ] Feature widgets import `flutter/widgets.dart` + `common.dart` only; Material/Cupertino stays in common.
- [ ] Existing `Custom*` widgets reused; a near-fit extended or a new one added only after the owner said yes.
- [ ] One build method per file; rendering helpers are extension methods (existing ones reused).
- [ ] Text through the common text widget (role + tone); spacing from the token scale.
- [ ] No legacy Material import; no `_buildX()`; no hardcoded gutter.
- [ ] New shared widget in the gallery test (light and dark).
- [ ] A screen with several choices that scrolls is a wizard (rule 10), or the change says why not.
- [ ] `flutter analyze` clean.

Reference: `GutterScope`, `PageBody` and `CustomSpacedColumn` in `ui_kit`,
`lib/presentation/user_auth/user_auth_tile.dart` (tile blueprint),
`lib/presentation/common/hooks/use_tab_controller.dart`,
`test/widget/common_gallery_test.dart`, `test/widget/vertical_spacing_test.dart`.
