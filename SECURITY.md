# Security and Data Privacy

## Data Classification

This repository is an educational project using
synthetically generated banking data.

It is not connected to a real banking institution.

## Repository Controls

Do not commit:

- Passwords and authentication tokens.
- Private keys and credential files.
- Environment files containing secrets.
- Generated CSV datasets.
- Python virtual environments.
- Sensitive account configuration.
- Unreviewed screenshots or query results.

## SQL Export Review

Five original schema exports passed SHA256 verification.

The configured preliminary SQL secret-pattern scan
reported zero potential findings.

This is not a comprehensive security audit.

## Snowflake Permissions

The demonstration uses SYSADMIN for project objects.

Production deployment would require dedicated
least-privilege roles and reviewed permissions.

## Reporting Security

The project does not claim production-grade
banking compliance, fraud detection, encryption
policy certification or access-control certification.

## Reporting Issues

Report repository security concerns privately
without publishing credentials or sensitive values.
