# Release checklist

## Standards and content

- [ ] Verify version-sensitive primary sources.
- [ ] Update `source-notes.md` and `CHANGELOG.md`.
- [ ] Confirm draft features are labeled as drafts.
- [ ] Confirm examples contain no sensitive data.
- [ ] Review security and compatibility rules.

## Validation

- [ ] Install `requirements-dev.txt`.
- [ ] Run unit tests.
- [ ] Validate the Skill structure.
- [ ] Validate the sample blueprint.
- [ ] Audit OpenAPI and AsyncAPI examples.
- [ ] Audit the repository package.
- [ ] Package `dist/skill.zip`.
- [ ] Confirm exactly one `SKILL.md` entrypoint.
- [ ] Confirm archive size is at most 25 MiB.
- [ ] Generate SHA-256 checksums.

## GitHub

- [ ] Create an annotated version tag.
- [ ] Confirm the release workflow passes.
- [ ] Review generated release notes.
- [ ] Attach `skill.zip` and checksums.
- [ ] Verify installation from the release asset.
