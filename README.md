# PAC Risk Control — PASS + FAIL Test Repository

Purpose: deterministic demo repository for the PAC policy-validation platform.

Expected intent:
- NETWORK: compliant fixture
- TLS: intentionally weak configuration
- SECRETS: intentionally fake hard-coded secret fixture
- OSS/VULNERABILITY: clean/simple fixtures unless the platform's scanner flags a dependency

All credentials in this repository are fake test values and must never be used outside this repository.

The platform's mocked metadata may still provide runtime/infrastructure facts. Repository scanners should collect repository-visible evidence from this source.
