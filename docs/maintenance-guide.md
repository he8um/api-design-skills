# Maintenance guide

## Update cadence

Review version-sensitive sources at least quarterly and before major releases. Prioritize OpenAPI, AsyncAPI, JSON Schema, OAuth/OIDC, GraphQL-over-HTTP, OWASP API Security, and relevant IETF drafts.

## Change classification

- Patch: corrections, clearer instructions, validator fixes without new required output
- Minor: new references, artifacts, validator warnings, or backward-compatible workflows
- Major: changed artifact schemas, new blocking validator rules, renamed files, or incompatible skill behavior

## Source review

1. Verify official latest versions.
2. Record changes in `source-notes.md`.
3. Identify impact on templates, validators, examples, and outputs.
4. Keep compatibility guidance for older toolchains where useful.
5. Add tests for changed rules.

## Validator maintenance

Keep validators deterministic, local, and safe for untrusted contract files. Avoid network access, arbitrary code execution, template evaluation, or following remote references.

## Release

Use the release checklist. Package from a clean tree, validate one entrypoint, generate checksums, and attach `skill.zip` to the GitHub release.
