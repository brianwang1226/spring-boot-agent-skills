# Spring Boot Agent Skills

[简体中文](README.zh-CN.md)

Free lite skills for coding agents (Claude Code, Cursor, Codex, WorkBuddy, and other
SKILL.md-compatible clients), plus pointers to the full rehearsal-verified versions
sold on Agensi and SkillPay.

Every paid skill below passed a rehearsal before listing: a sample project with
planted bugs/waste/vulnerabilities must be fully caught, and a clean sample must
score zero false positives.

## Install the free lite skills

With the [skills CLI](https://skills.sh) (Vercel's agent-skills tool):

```bash
npx skills add brianwang1226/spring-boot-agent-skills
```

Pick the skills and agents to install to; add `-g` for all projects. Or copy a
skill folder manually: `.cursor/skills/` (Cursor project), `~/.workbuddy/skills/`
(WorkBuddy), `.claude/skills/` (Claude Code).

## Free lite skills in this repo

| Skill | What it does |
|---|---|
| [spring-boot-test-slice-chooser](skills/spring-boot-test-slice-chooser/SKILL.md) | Picks the cheapest correct test slice (`@WebMvcTest`, `@DataJpaTest`, plain unit test…) for a Spring Boot class |
| [spring-boot-llm-waste-checklist](skills/spring-boot-llm-waste-checklist/SKILL.md) | Nine-pattern checklist for LLM cost waste in Spring Boot services |
| [spring-boot-security-checklist](skills/spring-boot-security-checklist/SKILL.md) | Nine-check pre-release security review: SQL injection, hardcoded secrets, Actuator exposure, weak JWT secrets… |
| [spring-boot-pq-migration-checklist](skills/spring-boot-pq-migration-checklist/SKILL.md) | Post-quantum migration self-check mapped to NSA PP-26-4956's six actions: TLS hybrid key exchange, certificate/JWT keys, JDK & Bouncy Castle gates |

## Full versions (paid, rehearsal-verified)

The lite skills are checklists. The full versions add bundled scanners, scored
reports, worked fix diffs, and shipped rehearsals you can re-run.

| Skill | Rehearsal result | Agensi | SkillPay （支付宝搜同名） |
|---|---|---|---|
| [Spring Boot Code Review](https://www.agensi.io/skills/spring-boot-code-review) | 8 planted bugs, all caught, 0 false positives | $9 | ¥50 |
| [Spring Boot Unit Test Generator](https://www.agensi.io/skills/spring-boot-unit-test-generator) | 36 tests generated, 8/8 bugs caught, 0 false positives | $9 | ¥50 |
| [Spring Boot Production Readiness Audit](https://www.agensi.io/skills/spring-boot-production-readiness-audit) | Planted-risk sample 27/100 → hardened 100/100 | $9 | ¥50 |
| [Spring Boot LLM Cost Audit](https://www.agensi.io/skills/spring-boot-llm-cost-audit) | Waste-planted sample 30/100, 11 findings → clean 100/100 | $9 | ¥50 |
| [Spring Boot Security Audit](https://www.agensi.io/skills/spring-boot-security-audit-scored-scan-real-fixes) | Vulnerability-planted sample 0/100, 36 findings, all 19 classes caught → hardened 100/100 | $9 | ¥50 |
| [Spring Boot TDD Workflow](https://www.agensi.io/skills/spring-boot-tdd-workflow) | Undisciplined sample 50/100, disciplined 100/100 | $9 | ¥50 |
| [Git Commit + PR + Changelog Automator](https://www.agensi.io/skills/git-commit-pr-and-changelog-automator) | Sloppy commits rewritten clean, validators green | $5 | ¥35 |
| [Daily Front Page](https://www.agensi.io/skills/daily-front-page) | Daily newspaper front-page generator | $5 | ¥35 |
| [AI Visibility Audit (AEO/GEO)](https://www.agensi.io/skills/ai-visibility-audit-aeo-geo-which-brands-ai-recommends) | Demo scan: 863 stored answers, 41% brand visibility, 21-action fix plan; scan cost ≈ $1.12 (50 questions × 6 engines) | $9 | ¥50 |
| [Local MoE Coding Agent Deployment — Run 552B Models on One PC](https://www.agensi.io/skills/local-moe-coding-agent-deployment-run-552b-models-on-one-pc) | 6 synthetic hardware profiles graded correctly (flagship / entry / Junie fast lane / not-qualified); generated build & serve commands match upstream docs verbatim; mock benchmark verified — real 552B inference not run locally (no NVIDIA hardware), all speeds source-labeled | $9 | ¥50 |
| [Spring Boot Post-Quantum Migration Audit (NSA 2026)](https://www.agensi.io/skills/spring-boot-post-quantum-migration-audit-nsa-2026) | Dual-layer PQC audit (kexdoctor machine layer + Java layer: TLS config, keystores, JWT, JDK/Bouncy Castle gates); planted vulnerable sample 18/100 FAIL with every item caught, hardened sample 93/100 PASS with zero false now/next findings; findings mapped to NSA PP-26-4956's six actions | $9 | ¥50 |

## Why Spring Boot-specific?

General agent frameworks (e.g. superpowers) enforce process discipline for any
language. These skills add the Spring Boot layer they don't cover: test slices
(`@WebMvcTest`, `@DataJpaTest`), MockMvc, Testcontainers, Spring Security and
Actuator hardening, and scored audit scanners that run against a real project.

## License

Lite skills in this repo: MIT. Paid skills are sold under their storefront terms.

## Try the decision table offline

From the repository root, run the following with Python 3.9+ and no dependencies.

```sh
python3 examples/slices.py controller
python3 examples/slices.py dialect
python3 -m unittest discover -s tests -v
```

The example searches the test goals in the shipped Markdown table. Compare
the MVC recommendation for controller validation with the real database
required for dialect-specific queries. The tests cover skill metadata,
Chinese catalog links and representative lookups. They do not invoke an LLM
or start Spring Boot.

To try the skill in Codex, copy the folder
`skills/spring-boot-test-slice-chooser` into your project's `.agents/skills/`,
start a new session and ask:

> Use spring-boot-test-slice-chooser for a Spring Boot 3.4 MVC order endpoint.
> How can I verify that invalid input returns 400 while isolating the service?

Expect `@WebMvcTest`, `MockMvc` and a service double via `@MockitoBean`.

## Third-party bundled skill (backup)

`third-party/muse-xkit/` bundles **muse-xkit** by Jonnyhlkw (MIT,
https://github.com/Jonnyhlkw/muse-xkit) — login-free read-only X access for
agents. It is not an original skill of this repo and is not sold; it is kept
here so it can be restored in one step after a Muse reset. See
`third-party/muse-xkit/README.md` for restore steps and the required safe
configuration (`run.sh` wrapper).
