---
name: spring-boot-security-checklist
description: Use when reviewing a Spring Boot project's security before release — checking for SQL injection, hardcoded secrets, missing authorization, CSRF/CORS misconfiguration, exposed Actuator endpoints, weak JWT secrets, error leakage, and sensitive logging. Nine concrete checks with a detection cue and a fix sketch for each.
---

# Spring Boot Security Checklist

Scan the codebase and `application.yml` for each pattern. For every hit, report:
file:line, the attack it enables, severity (HIGH / MEDIUM), and the fix. Never print
secret values in the report — location and length class only. Any secret that was ever
hardcoded must be rotated, not just moved.

## The nine checks

1. **Hardcoded secrets (HIGH)** — literal `password` / `secret` / `api-key` values in config or string-literal assignments in Java. Detection cue: secret-shaped keys whose value is not a `${ENV}` placeholder. Fix: environment variable or secret manager, then rotate the exposed value (git history keeps it forever).
2. **SQL injection (HIGH)** — SQL/JPQL assembled with `+` concatenation or `String.format`, e.g. `"... WHERE name = '" + name + "'"`. Fix: bound parameters everywhere (`?`, named params, `setParameter`, derived queries); dynamic sort columns through an allow-list enum only.
3. **Missing authorization (HIGH)** — `anyRequest().permitAll()` or `permitAll` on `/**`. Fix: default-deny `anyRequest().authenticated()`, `permitAll` only for login/health/signature-verified webhooks, role checks (`hasRole`, `@PreAuthorize`) on sensitive endpoints.
4. **CSRF disabled (MEDIUM, conditional)** — `.csrf(csrf -> csrf.disable())`. Fine only for stateless token APIs that never authenticate via cookies; with cookie/session auth it is a real hole. Fix: keep the default; `CookieCsrfTokenRepository` for SPA front-ends.
5. **Actuator exposed (HIGH)** — `management.endpoints.web.exposure.include=*` or `env`/`heapdump`/`beans` in the include list; `show-details=always` is MEDIUM. `/actuator/env` and `/actuator/heapdump` disclose config and memory. Fix: expose `health,info` only, separate management port on an internal interface, `show-details=when-authorized`.
6. **CORS wildcard (MEDIUM; HIGH with credentials)** — `allowedOrigins("*")`. With `allowCredentials(true)` any website can make authenticated calls as the victim. Fix: enumerate real front-end origins; never pair credentials with `*`.
7. **Weak JWT secret (HIGH)** — HS256 secret under 32 random bytes or a human passphrase (`mysecret`, `123456`). One captured token + offline brute-force = forged tokens for any user. Fix: 32+ random bytes from a secret manager, rotate; prefer RS256/ES256 when multiple services verify.
8. **Error details leaked (MEDIUM)** — `printStackTrace()`, exception messages in response bodies, `server.error.include-stacktrace=always`. Stack traces hand attackers package structure and versions. Fix: generic error body `{code, message, cid}`, details logged server-side under the correlation id.
9. **Sensitive values in logs (MEDIUM)** — log lines carrying passwords, tokens, secrets, or Authorization headers. Logs get shipped and retained; a logged password is a stored password. Fix: log ids and outcomes only; mask token-shaped strings; audit old archives and rotate anything found.

## Worked example

Finding: `SecurityConfig` has `anyRequest().permitAll()` + CSRF disabled, and
`application.yml` exposes Actuator `include: "*"` on the public port.

- Checks: #3 (authorization off), #4 (CSRF off — matters because the front-end uses cookie sessions), #5 (`/actuator/env` reachable unauthenticated → DB password readable, compounding #1).
- Fix sketch: default-deny with `/api/public/**` + `/actuator/health` permitted and `/api/admin/**` role-gated; CSRF back on with `CookieCsrfTokenRepository`; Actuator trimmed to `health,info` on management port 8081; rotate the DB password that `/actuator/env` could have disclosed.
- Verification: unauthenticated `GET /actuator/env` returns 401/404; `POST` without CSRF token returns 403; admin endpoint without ADMIN role returns 403.

## Output format

A table: check #, location, attack enabled, severity, fix, verification step. End with
the HIGH findings in fix order and a rotation list for every secret that was ever
hardcoded.

---

*Free lite skill by Brian Wang. The full Spring Boot Security Audit — a scored audit (0–100) with a bundled scanner that finds these patterns automatically, severity triage with false-positive guidance, worked fix diffs, and a shipped rehearsal (vulnerability-planted sample scored 0/100 with 36 findings and all nineteen classes caught, hardened sample 100/100 with zero false positives) — is the full version on [Agensi](https://www.agensi.io/skills/spring-boot-security-audit-scored-scan-real-fixes) and SkillPay （支付宝搜同名）.*
