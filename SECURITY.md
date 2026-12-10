# Security policy

## Scope

PromptGuard DSL is an educational local-fixture interpreter. It reads fixture files only from `samples/`, does not call an AI model, and does not provide comprehensive prompt-injection or data-loss-prevention detection. Do not treat a passing report as a security assurance.

The interpreter rejects fixture paths that escape `samples/` and limits fixtures to 100 KB. These safeguards do not make untrusted repository code or an untrusted host safe to run.

## Reporting a vulnerability

Please report suspected vulnerabilities privately through GitHub's **Report a vulnerability** option for this repository (Security Advisories). Include affected versions, a concise impact description, and a minimal safe reproduction. Avoid public issue disclosure until a fix or coordinated disclosure plan is available.

Do not include real credentials, personal information, or other sensitive fixture data in a report.

## Supported versions

The initial 1.0.0 release candidate is the only version under preparation. A published support policy will be established when a release is approved.
