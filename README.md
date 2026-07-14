# API Design Skills

Production-grade API architecture, contract design, security, governance, testing, and troubleshooting for AI agents.

`api-design-skills` teaches an agent to design APIs as durable product contracts and to produce implementation-ready artifacts rather than generic endpoint suggestions.

## What it covers

- REST and HTTP API architecture
- OpenAPI 3.2 and OpenAPI 3.1 compatibility mode
- JSON Schema data modeling
- AsyncAPI 3.1 and event-driven APIs
- GraphQL schema and transport design
- gRPC and Protocol Buffers
- signed webhooks, CloudEvents, SSE, and WebSocket
- OAuth, OpenID Connect, workload identity, DPoP, mTLS, and FAPI-style profiles
- authorization and multi-tenant isolation
- OWASP API Security threat modeling
- RFC 9457 Problem Details
- idempotency, retries, concurrency, caching, pagination, and long-running operations
- compatibility, versioning, deprecation, and sunset
- contract testing, conformance, observability, SLOs, and governance
- audits and troubleshooting

## Primary outputs

The skill can generate:

- `api-blueprint.json`
- `openapi.yaml` / `openapi.json`
- `asyncapi.yaml` / `asyncapi.json`
- JSON Schema files
- GraphQL SDL
- protobuf service definitions
- webhook contracts and event envelopes
- API security profiles and threat models
- RFC 9457 problem catalogs
- compatibility and breaking-change reports
- contract test plans
- implementation and migration plans

## Repository structure

```text
api-design-skills/
├── SKILL.md
├── agents/openai.yaml
├── references/
├── scripts/
└── assets/
    ├── api-blueprint.schema.json
    ├── api-security-profile.schema.json
    └── templates/
```

The repository also includes examples, tests, CI, release automation, and portable packaging tools.

## Install

Download `skill.zip` from a release and add it to a compatible Skills library.

The packaged archive contains exactly one skill entrypoint:

```text
api-design-skills/SKILL.md
```

## Local validation

```bash
python -m pip install --requirement requirements-dev.txt
python -m unittest discover -s tests -v
python tools/validate_skill.py api-design-skills
python api-design-skills/scripts/validate_api_blueprint.py examples/api-blueprint.json
python api-design-skills/scripts/audit_openapi.py examples/openapi.yaml
python api-design-skills/scripts/validate_asyncapi.py examples/asyncapi.yaml
python api-design-skills/scripts/audit_api_package.py .
```

## Package the skill

```bash
python tools/package_skill.py api-design-skills dist
```

The command creates `dist/skill.zip` and refuses packages larger than 25 MiB or packages with an invalid skill entrypoint.

## Validator scope

The bundled validators are intentionally conservative and dependency-light. They catch high-value contract and security defects, but they do not replace official specification validators, gateway-specific validation, generated-client compilation, or implementation conformance tests.

Use the contract with the actual delivery toolchain and record compatibility results.

## Standards baseline

The skill references current primary standards and explicitly separates stable specifications from drafts and vendor guidance. The baseline is documented in [`source-notes.md`](api-design-skills/references/source-notes.md).

Key baselines include:

- OpenAPI 3.2.0
- JSON Schema 2020-12
- AsyncAPI 3.1.0
- RFC 9110 HTTP Semantics
- RFC 9111 HTTP Caching
- RFC 9457 Problem Details
- RFC 9700 OAuth 2.0 Security BCP
- OWASP API Security Top 10 2023

## Example prompts

See [`examples/prompts.md`](examples/prompts.md).

## Security

Do not include credentials, private keys, production tokens, internal-only hosts, or personal data in contracts, examples, issues, or pull requests. Report vulnerabilities privately according to [`SECURITY.md`](SECURITY.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

MIT
