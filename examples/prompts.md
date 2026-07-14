# Example prompts

## Design a public REST API

> Design a secure public API for a multi-tenant invoicing platform. Produce an architecture report, API blueprint JSON, OpenAPI YAML, RFC 9457 problem catalog, OAuth/OIDC security profile, compatibility policy, and test plan. Assume external partner developers and strict cross-tenant isolation.

## Design an event-driven integration

> Design an event API for order lifecycle changes over Kafka. Produce AsyncAPI 3.1 YAML, event schemas, delivery and replay semantics, schema-evolution policy, consumer idempotency rules, dead-letter behavior, observability fields, and security controls.

## Audit an OpenAPI contract

> Audit this OpenAPI document for semantics, security, consistency, SDK readiness, pagination, errors, idempotency, authorization, compatibility, and OWASP API risks. Return findings with severity, evidence, remediation, and a corrected contract.

## Compare API versions

> Compare the old and new OpenAPI contracts. Identify breaking, risky, additive, and documentation-only changes. Produce compatibility-report.json and a migration plan. Do not approve removal until consumer usage and deprecation requirements are addressed.

## GraphQL security review

> Review this GraphQL schema and resolver model for object and field authorization, query cost, batching abuse, depth/alias limits, N+1 performance, pagination, persisted operations, introspection policy, and sensitive data exposure.

## gRPC design

> Design a protobuf and gRPC service for internal inventory allocation. Include service boundaries, unary versus streaming choices, deadlines, idempotency, retryable status codes, authorization, protobuf evolution rules, observability, and HTTP transcoding tradeoffs.

## Webhook contract

> Design a signed webhook platform with registration, secret rotation, canonical signing, replay protection, delivery IDs, retries, dead-letter handling, endpoint quarantine, manual redelivery, event versioning, and delivery observability.
