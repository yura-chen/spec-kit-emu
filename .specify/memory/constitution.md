<!--
Sync Impact Report
- Version change: template -> 1.0.0
- Modified principles: placeholder principles replaced with concrete Python emulator principles
- Added sections: Engineering Standards; Delivery Workflow and Quality Gates
- Removed sections: none
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (constitution gate already present)
  - ✅ .specify/templates/spec-template.md (requirements and success criteria align)
  - ✅ .specify/templates/tasks-template.md (test-first and phased delivery align)
  - ✅ .specify/templates/commands/*.md (directory not present, no action required)
- Deferred TODOs: none
-->

# LED Lamp Emulator Constitution

## Core Principles

### I. Python-First Maintainability
All production code MUST target Python 3.11+ and use explicit type hints for public
interfaces. New modules MUST keep a single responsibility and include docstrings for
non-obvious behavior so emulator rules stay understandable as the protocol surface
grows.

### II. Protocol Fidelity Over Convenience
Device communication behavior MUST follow the controller specification and observed
device behavior, even when that increases implementation complexity. Any intentional
deviation MUST be documented in feature specs and tested as a known compatibility
exception.

### III. Test-First Emulation Safety (Non-Negotiable)
Behavior changes MUST start with failing tests (unit and/or integration) that capture
expected lamp state transitions, command parsing, and error handling. Implementation is
accepted only after tests pass locally and no existing compatibility tests regress.

### IV. Deterministic State and Time Control
State transitions MUST be deterministic and reproducible. Time-dependent logic MUST be
driven through injectable clocks or controllable schedulers so tests can validate fades,
timers, and scene transitions without flakiness.

### V. Observability and Backward Compatibility
Runtime behavior MUST emit structured logs for command input, state changes, and
warnings without leaking secrets. Public command/response contracts MUST remain backward
compatible unless a versioned breaking change is explicitly approved and documented.

## Engineering Standards

- Packaging and tooling MUST use a single canonical path (`pyproject.toml`) for
  dependencies, linting, and test commands.
- Static checks MUST include formatting and linting before merge (for example:
  `ruff format`, `ruff check`, and equivalent configured tooling).
- Project layout SHOULD separate protocol handling, state model, transport adapters, and
  test fixtures to keep hardware emulation logic isolated.
- External I/O (serial, sockets, files) MUST be abstracted behind interfaces so emulator
  core logic remains testable without hardware.

## Delivery Workflow and Quality Gates

- Every feature starts with `/speckit.specify`, then `/speckit.plan`, then
  `/speckit.tasks`; implementation begins only after constitution checks pass.
- Each user story MUST define independent acceptance scenarios and measurable success
  criteria before coding.
- Pull requests MUST show: test evidence, compatibility impact, and any protocol
  assumptions introduced.
- Releases SHOULD include a short changelog section listing behavior changes relevant to
  Brightlight controller users.

## Governance

This constitution is the top-level engineering policy for this repository and overrides
conflicting local conventions.

Amendment process:
- Propose changes in a pull request that includes rationale, migration impact, and
  affected templates or workflows.
- Require at least one reviewer approval before merge.
- Update version using semantic versioning:
  - MAJOR: principle removals or incompatible governance changes.
  - MINOR: new principle/section or materially expanded guidance.
  - PATCH: clarifications, wording improvements, or typo fixes.

Compliance process:
- Every plan MUST include a constitution check and document any justified exceptions.
- Every implementation PR MUST confirm compliance with test-first, determinism, and
  backward compatibility principles.
- Temporary exceptions MUST include expiry criteria and owner.

**Version**: 1.0.0 | **Ratified**: 2026-04-15 | **Last Amended**: 2026-04-15
