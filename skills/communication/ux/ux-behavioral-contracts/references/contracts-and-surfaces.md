# Contract schemas, A2UI invariants, and evidence boundaries

## Flow statecharts and the 8-state screen envelope

Represent each user flow as a finite directed graph with an initial state, terminal states, and typed transitions:
- **Reachability and route bijection**: every state must be reachable from `initial`, every non-terminal state must have at least one recoverable outgoing transition, and every application route/tab/surface must map to a declared state.
- **Asynchronous boundedness**: states performing I/O (`loading`, `syncing`, `validating`, `reauth`) require a positive `timeoutMs` and an explicit `onFailure` target (`error_*` or `degraded_*`).
- **Four-class failure recovery**: classify every user-visible failure as `user-fixable` (inline field guidance), `retryable` (preserve draft + retry control), `degraded` (render labeled cached data), or `fatal` (preserve progress + support/export path; never raw stack traces).
- **Offline and process-death survival**: queue offline writes with idempotency keys and visible pending counts; persist active navigation/session drafts (`rememberSaveable` / `SavedStateHandle` on Android, `IndexedDB` / `localStorage` on Web) so rotation, foldable resize, or 2 GB RAM background eviction restores the exact task step.

## Multi-form-factor adaptation (Mobile, Tablet, Web/Desktop)

Keep semantic token roles, outcome labels, epistemic provenance pills, and data-safety behavior identical across surfaces while adapting layout grammar:
- **Compact Mobile (`<600px` / `<600dp`)**: single-pane flow, bottom navigation bar (`<=5` labeled items), thumb-zone primary CTA (`>=48dp/px`), zero horizontal overflow at `320 CSS px` and `200%` font scale.
- **Medium & Expanded Tablet (`600-839dp/px` and `>=840dp/px`)**: left `NavigationRail`, multi-column metrics, and two-pane master/detail or timeline/cockpit split views so secondary context stays visible without modal stacking.
- **Web & Desktop (`>=1024px`)**: responsive sidebar or split workspace, full keyboard operation (`Tab`, `/`, `Esc`), `:hover` and `:focus-visible` outlines (`>=3:1`), `forced-colors` borders, and local-only fonts/assets (`<=200 KiB` compressed initial JS budget).

## Declarative A2UI v1.0 surface verification

When an application or agent emits A2UI v1.0 JSON messages (`createSurface`, `updateComponents`, `updateDataModel`):
- **Catalog admission (`catalog.json`)**: every interactive component type must require an accessible label property, bind to approved token roles and `>=44-48px` target dimensions, and forbid raw script/style injection.
- **Adjacency DAG & budget checks**: `updateComponents` flat component lists must have a rooted acyclic hierarchy, zero dangling `child`/`children` IDs, valid `{"@path": "/..."}` bindings against `updateDataModel`, at most one primary CTA per surface state, and explicit degraded/unresolved state slots.

## UXAssay evidence and total-reducer authority

`UXAssay` (`ux-assay`) enforces `Authority <= Evidence <= Observed Scope` over the 4-state join-semilattice (`ToolFailure (3) > Fail (1) > Inconclusive (2) > Pass (0)`):
- `scan` (`check`) evaluates deterministic static contracts, statechart graphs, token contrast/Indic line-height algebra, A2UI surfaces, and source adapters (`Compose` / `Web`), leaving required behavioral commands `NotRun` (`Inconclusive` when commands are configured, `Fail` on any blocking violation).
- `verify` executes literal `argv` behavioral and chained verifiers (`HTML5Assay`, `CssAssay`, `TypeScriptAssay`, `KotlinAssay`, `STEAssay`, unit/layout suites) and re-observes pre/post SHA-256 input digests.
- `assess` combines the unaltered `verify` receipt with human/device empirical attestations (keyboard, TalkBack, VoiceOver, `n>=5` SEQ usability checks) bound to the exact `uiClosureSha256`; any UI byte change marks prior human signoffs `stale` (`Inconclusive`).

## Primary standards

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [ACT Rules Format 1.1](https://www.w3.org/TR/act-rules-format/)
- [W3C Design Tokens Specification 2025.10](https://www.w3.org/community/design-tokens/) and [DESIGN.md format](https://github.com/google-labs-code/design.md)
- [A2UI v1.0 Specification](https://a2ui.org/specification/v1.0-a2ui/)
- [GOV.UK Service Standard](https://www.gov.uk/service-manual/service-standard) and [ISO 9241-110](https://www.iso.org/standard/75258.html)
- India public ICT: RPwD Act 2016, BIS IS 17802 (EN 301 549), and GIGW 3.0 (requires independent STQC audit; never claim certification from automated scans).
