# Security policy

## Reporting

Do not open a public issue for vulnerabilities involving credential exposure, authorization bypass, cross-tenant access, malicious contract parsing, workflow compromise, or validator command execution.

Use GitHub private vulnerability reporting when enabled. Include affected version, impact, reproduction steps, and a minimal redacted example.

## Scope

Security-relevant components include:

- Skill instructions that could encourage unsafe API designs
- contract and package validators
- example OpenAPI and AsyncAPI files
- GitHub Actions and release packaging
- schema and template assets
- documentation that misrepresents draft or insecure standards

## Handling sensitive material

Never submit:

- API keys, OAuth client secrets, access or refresh tokens
- private keys or certificates with private material
- production hostnames that are not public
- personal or customer data
- proprietary contracts without authorization

## Supported versions

The latest release receives security fixes. Older releases may be updated when a severe defect makes their guidance materially unsafe.
