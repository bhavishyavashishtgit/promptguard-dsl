# Security policy

## Scope

PromptGuard DSL is an educational local-fixture interpreter. In a source checkout, it reads bundled fixtures from `backend/promptguard_dsl/data/samples/`; an installed package reads its bundled package data. It does not call an AI model and does not provide comprehensive prompt-injection or data-loss-prevention detection. Do not treat a passing report as a security assurance.

The interpreter rejects fixture paths that escape the bundled samples directory and limits fixtures to 100 KB. These safeguards do not make untrusted repository code or an untrusted host safe to run.

## Reporting a vulnerability

Please report suspected vulnerabilities privately through GitHub's **Report a vulnerability** option for this repository (Security Advisories). Include affected versions, a concise impact description, and a minimal safe reproduction. Avoid public issue disclosure until a fix or coordinated disclosure plan is available.

Do not include real credentials, personal information, or other sensitive fixture data in a report.

## Supported versions

The v1.0.0 GitHub Release remains published. Version 1.1.0 is being prepared for the first PyPI publication and is not yet available there. A supported-version policy will be established separately.
