# Changelog

Notable changes per release, newest first. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow
[Semantic Versioning](https://semver.org/) (`.claude-plugin/plugin.json`). Each version has a
GitHub release with the same notes.

## [2.3.1] - 2026-12-03

### Fixed
- `update-deps`: `deps_update.py` stops the Gradle daemon (`gradlew --stop`) after its Android builds
  (`--agp`, `--native`), so no idle Gradle and Kotlin daemons stay behind.

## [2.3.0] - 2026-12-03

### Added
- `update-deps`: the Android toolchain per app. `deps_update.py` reports AGP, the Kotlin plugin and
  the Gradle wrapper against their latest stable release; `--apply --agp` raises AGP (a new major
  only with `--majors`), moves the Gradle wrapper to the minimum that AGP asks for, and verifies
  with an Android debug and release build (R8). The runbook adds the project's Android gate.

## [2.2.2] - 2026-12-01

### Security
- `widget-composition-and-layout`: the was/wordt mockserve serves a folder of symlinks to what the
  boards load, never the repo root (credentials, readable through DNS rebinding).

## [2.2.1] - 2026-12-01

### Fixed
- `widget-composition-and-layout`: a was/wordt board shows screenshot and proposal at the size of
  the capture's device (one CSS pixel per point, e.g. 440×956 for a 1320×2868 capture) instead of a
  fixed 390×844, and uses the capture's lossless PNG rather than a JPG copy.

## [2.2.0] - 2026-12-01

### Added
- `widget-composition-and-layout`: UI changes start as a was/wordt proposal. A board per topic
  puts the current screenshot (Was, with its capture date) next to a live HTML proposal at
  device size (Wordt), served by a local mockserve from the repo root; the owner picks per
  screen before any Flutter code. The build uses the existing common widgets (a missing or
  changed one is proposed first); afterwards the recaptured screenshot is compared with the
  chosen proposal and the diff gets a terse one-line-per-finding review, reuse included.

## [2.1.0] - 2026-11-30

### Added
- `presentation-chip-wrap`: a `Wrap` in feature code whose arguments hold a chip is refused;
  chip rows go through the app's common chip-wrap widget, so every screen keeps the same gaps
  between chips and between lines (they drifted between 0, 4 and 8 px).

## [2.0.0] - 2026-11-30

### Changed
- **Breaking:** `signals-in-services` refuses an import of any `signals*` package in
  `lib/services/` (`signals_kit` and `signals_core` passed before).
- **Breaking:** a `.claude/flutter-signals.json` that is not valid JSON stops the check with
  exit 2 (the hook blocks with the reason). It used to count as empty, which dropped every
  baseline and let `--write-baseline` write the file again without its old content.
- Skill descriptions are short "Use when …" triggers (3,452 characters together, was 9,869),
  so they survive a long skill list.
- `testing-strategy` rule 13: while working, run only the tests that cover the change; the
  full suite runs once, in CI or at the end.
- "Reuse before building" names the shared packages first (`signals_kit`, `ui_kit`,
  `auth_engine`, `auth_screens`, `invite_kit`, `step_kit`); references follow.
- `--repo` no longer walks `build/` and `node_modules/` (38 s to 3 s on an app). Platform
  and site folders are skipped only at the top level, so `lib/**/web/` is checked.
- `deps_update.py`: a timeout or a missing tool ends that project with an error line, not
  the whole run; the newest tag of an own package is a release tag, never a prerelease.

### Added
- An unknown rule name in the config gets a warning; in `--write-baseline` it is an error.
- A fixture for `flutter-localizations-import`, a self-check for `deps_update.py`, and a
  GitHub Actions workflow that runs `scripts/test_checks.sh`.

### Removed
- **Breaking:** the `nuc-ci-runner` runbook (one owner's own hardware, not app-neutral).
- Remaining app-specific wording in `update-deps` and the reference lines.

## [1.12.0] - 2026-11-26

### Added
- `widget-composition-and-layout` rule 10: a screen where the person makes several choices
  and that would scroll is a wizard as the first proposal (one section per screen, segmented
  progress with "step x of n · name", overview and summary, a draft per step shown in the
  wizard and on the action that opens it, presets before free text), built on `step_kit`'s
  `WizardState`. A checklist line in the definition of done.
- `signals-flutter-conventions`: the multi-step primitive is `step_kit` `WizardState`.

## [1.11.1] - 2026-11-26

### Security
- `deps_update.py`: a git dependency's url and the remote's tag names can no longer reach git
  as options. Only https, ssh and git urls are queried (with `--` before the url), only plain
  version tags are kept, and `rev-list` gets `--end-of-options` and a `refs/tags/` range.

## [1.11.0] - 2026-11-26

First public release.

### Added
- `update-deps`: own git packages come first. `deps_update.py` lists each app's git
  dependencies (pinned ref, newest remote tag, untagged local commits, uncommitted changes),
  marks a blocked package whose solver chain names one as "held by own package", and with
  `--all` runs packages before apps. The skill gets step 2b and a checklist line.
- `update-deps`: CI must run the same Flutter SDK as the machine; report a difference and move
  the pin with an SDK upgrade.
- README: links to the shared packages for this stack (`auth_engine`, `signals_kit`,
  `invite_kit`, `step_kit`).

### Changed
- App-specific references replaced by generic wording and examples; runbooks point to the
  app's own `OPERATIONS.md` / release docs for its scripts and paths.

## [1.10.0] - 2026-11-25

### Added
- Buttons within common's bounds: variant, size and palette accent instead of local styles.
- Few font sizes, used everywhere: a fixed small type scale, no per-card variants.

### Changed
- Follow the signals_flutter docs: `SignalBuilder`, not the deprecated `Watch` /
  `.watch(context)`.

## [1.9.0] - 2026-11-24

### Added
- Text and spacing within common's bounds: feature code takes text roles and spacing from the
  common layer.

## [1.8.0] - 2026-11-24

### Added
- Layering rule and checks: feature widget → `Custom*` widget → Material/Cupertino; only the
  common layer imports `material_ui` / `cupertino_ui`; one build method per file.

## [1.7.0] - 2026-11-10

### Added
- Manual runbooks `store-media` (screenshots, demo videos, media site) and `nuc-ci-runner`
  (a self-hosted GitHub Actions runner for CI and Android releases).

## [1.6.1] - 2026-11-05

### Fixed
- `update-deps`: allow the `protobufjs` and `re2` install scripts when updating the global
  Firebase CLI.

## [1.6.0] - 2026-11-05

### Added
- `update-deps`: update the global Firebase CLI too.

## [1.5.0] - 2026-10-31

### Added
- `update-deps`: Flutter SDK channel check, newer release and the change list since the
  installed revision.

## [1.4.0] - 2026-10-25

### Added
- Lessons from two production apps on this stack; checks for a plain `futureSignal` and for
  `Math.random` in backend handlers.

## [1.3.0] - 2026-10-24

### Added
- `update-deps` runbook and `deps_update.py`; iOS through Swift Package Manager only.

## [1.2.0] - 2026-10-22

### Added
- `ActionPhase`: once-per-key backend actions with a visible phase.

## [1.1.0] - 2026-10-08

### Added
- Visible waiting: load-phase and async-safety rules.

## [1.0.0] - 2026-09-24

### Added
- The plugin: skills and convention checks for signals Flutter apps, installable from the
  GitHub marketplace.
