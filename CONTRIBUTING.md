# Contributing

Contributions should improve correctness, interoperability, security, or execution quality without turning the skill into a generic API encyclopedia.

## Principles

- Prefer primary specifications and official guidance.
- Separate normative standards from local style preferences.
- Keep `SKILL.md` focused; place deep material in one-level reference files.
- Add deterministic scripts only when they materially improve reliability.
- Never add real credentials, private endpoints, customer data, or proprietary contracts.
- Mark drafts and experimental profiles explicitly.

## Workflow

1. Create a focused branch.
2. Update the skill and relevant references.
3. Add or update tests for validator behavior.
4. Run the full validation suite.
5. Update `CHANGELOG.md` for user-visible changes.
6. Open a pull request describing the standard/source basis, compatibility impact, and validation performed.

## Validation

```bash
python -m pip install --requirement requirements-dev.txt
python -m unittest discover -s tests -v
python tools/validate_skill.py api-design-skills
python api-design-skills/scripts/validate_api_blueprint.py examples/api-blueprint.json
python api-design-skills/scripts/audit_openapi.py examples/openapi.yaml
python api-design-skills/scripts/validate_asyncapi.py examples/asyncapi.yaml
python api-design-skills/scripts/audit_api_package.py .
python tools/package_skill.py api-design-skills dist
```

## Reference updates

For version-sensitive changes include:

- specification title and version
- official primary URL
- publication or retrieval date
- whether the source is normative, draft, or practitioner guidance
- migration impact on existing outputs

Do not copy large passages from standards. Synthesize operational guidance and preserve attribution in `source-notes.md`.

## Validator changes

Every new blocking rule requires:

- a clear defect or security risk
- a positive test
- a negative test
- actionable error wording
- consideration of false positives

Warnings should identify incomplete production readiness without pretending to prove a defect.
