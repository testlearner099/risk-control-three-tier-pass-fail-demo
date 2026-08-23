# Expected PAC Test Intent

This repository is designed to exercise a mixed result.

Likely repository-visible signals:
- Network: compliant configuration fixture exists.
- TLS: plaintext HTTP / no TLS fixture should be detectable if the scanner evaluates TLS configuration.
- Secrets: fake hard-coded values should be detectable by a secret scanner.
- Code: application itself is intentionally simple; no additional vulnerability is required.

Important:
The actual PAC result is determined by the scanners and OPA policy in the running platform. This file describes the intended test case, not a guaranteed policy result.
