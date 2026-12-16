# Release roadmap

Local copy of the versioned roadmap kept in [issue #8](https://github.com/larrybillinger/waterflow/issues/8), as that issue requests. The issue stays the discussion thread; this file is the in-repository record. Portfolio coordination lives in [CumulativeProjectImprovements](https://github.com/larrybillinger/CumulativeProjectImprovements) ([portfolio coverage](https://github.com/larrybillinger/CumulativeProjectImprovements/blob/main/planning/portfolio-coverage.md)).

Verified when this file was created (2026-12-14): `main` at `c648d173f73e`, `VERSION` = `v0.3.1`. Installed/deployed version is not recorded here unless the evidence below says so.

A roadmap entry is a planning allocation, not a release, merge or deployment approval. Patch numbers are allocated only when a defect exists. Documentation-only and CI-only changes do not bump the runtime version.

## Roadmap — 2026-12-11

**Baseline:** v0.3.1 main; studio/VERSION v0.1.0 independently.

**Current/next candidate:** v0.3.1 — integrated Classic/Advanced Dam Studio; scientific and live graphics acceptance pending.

| Target version | Scope | Status |
|---|---|---|
| v0.4.0 | proposed validated terrain/region import and simulation benchmarks | Planned / conditional |
| v0.5.0 | proposed scenario comparison, documentation and results export | Planned / conditional |
| v0.6.0 | proposed secure Updates menu and operational hardening | Planned / conditional |
| v1.0.0 | only after documented scientific limits and validated behavior | Planned / conditional |

Numbers are proposed planning allocations except explicitly existing candidates; no dates promised. Future patch numbers are allocated only when a defect exists, not pre-created. Existing feature/production holds remain. Reconcile exact branch metadata before freezing a release.

**Sources and constraints:** planning/project-state.md; studio/VERSION. Coordinate studio subcomponent version separately; experimental simulation is not an authoritative flood forecast or emergency decision tool.

## Change history

- 2026-12-14 — Created from issue #8 (Claude, hub report 00076). No version, code or deployment change.

- 00092: v0.3.2 upstream tile safety patch candidate for #11/#12; 0.4.0 benchmark/terrain work remains separate.
