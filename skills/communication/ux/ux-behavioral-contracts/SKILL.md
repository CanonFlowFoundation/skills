---
name: ux-behavioral-contracts
description: "Design, implement or verify behavioral UX statecharts, 8-state screen coverage, design tokens, A2UI surfaces, and responsive accessibility budgets."
---

# Behavioral UX contracts and multi-surface verification

Separate visual styling from behavioral topology. Bind every user-facing screen or declarative surface to a reachable state in an explicit flow statechart; forbid orphan screens, dead-end error states, and unbounded asynchronous transitions without a timeout and failure destination.

Declare all eight operational states for each screen—first-run empty, loading, partial/stale, user error, system error, offline, auth/permission, and extreme content—or record a justified exclusion. Preserve user-entered draft data across validation, network, offline, and re-authentication transitions, and persist resumable state across OS process death or browser tab eviction.

Enforce countable cognitive and form-factor budgets rather than informal heuristics: limit primary actions and simultaneous decisions per screen, bound visible form inputs, avoid redundant entry (WCAG 2.2 SC 3.3.7), allow paste/autofill for authentication (SC 3.3.8), and adapt navigation across compact mobile (`<600px/dp` bottom bar), medium/expanded tablet (`>=600px/dp` rail and split pane), and desktop/web (`>=1024px` keyboard-first two-pane with hover and focus states).

Map visual presentation through semantic design tokens (`DESIGN.md` or W3C DTCG `2025.10`) across light, dark, and `forced-colors` themes with verified WCAG 2.2 AA contrast (`4.5:1` text, `3:1` controls/focus), `>=44-48px/dp` touch targets (`24px` WCAG floor), `>=1.6` line-height for tall Indic/Tamil glyphs, `prefers-reduced-motion` fallbacks, and scroll/inset clearance so sticky bars never obscure focus (SC 2.4.11).

Validate both authored UI source (Web HTML/CSS/TS, Jetpack Compose, SwiftUI, Flutter, Tauri) and declarative A2UI v1.0 streams (`catalog.json`, `createSurface`, `updateComponents`, `updateDataModel`) as inert artifacts via `UXAssay` and chained language/web verifiers. Never treat self-reported `status = Enforced` flags or stale signoffs as passing evidence.

Read [contract schemas, A2UI invariants, and evidence boundaries](references/contracts-and-surfaces.md) when authoring `ux/ux-contract.json` or wiring `ux-assay`. Automated static and headless checks catch structural defects (~57% of issue volume across ~32% of WCAG criteria) and never prove complete WCAG 2.2 AA, GIGW 3.0 / IS 17802 certification, TalkBack/VoiceOver reading sense, or real-user task comprehension.
