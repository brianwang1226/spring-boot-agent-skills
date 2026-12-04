---
name: spring-boot-test-slice-chooser
description: Use when writing or fixing tests for a Spring Boot class and you must choose between a plain unit test, @WebMvcTest, @DataJpaTest, @WebFluxTest, or a full @SpringBootTest. Picks the cheapest slice that still proves the behavior, and flags slice anti-patterns.
---

# Spring Boot Test Slice Chooser

## The rule

Test at the cheapest level that can actually fail for the reason you care about.
Every step up the slice ladder costs startup time and flakiness; every step down
risks testing a mock instead of your code.

## Decision table

| What you are proving | Use | Why |
|---|---|---|
| Pure logic in a service/util (calculations, branching, mapping) | Plain JUnit 5 + Mockito, no Spring | Fastest; Spring adds nothing when there is no wiring to prove |
| Controller request mapping, status codes, JSON shape, validation errors | `@WebMvcTest(YourController.class)` + `MockMvc` | Loads only the web layer; mock the service with `@MockitoBean` (Boot 3.4+) / `@MockBean` (older) |
| Repository queries, derived methods, `@Query`, entity mappings | `@DataJpaTest` | In-memory DB by default; proves JPA mapping and query syntax |
| Repository behavior that depends on the real database dialect (JSON columns, native SQL, collation) | `@DataJpaTest` + Testcontainers, `@AutoConfigureTestDatabase(replace = Replace.NONE)` | H2 silently passes dialect-specific bugs |
| Security rules on endpoints (401/403, role checks) | `@WebMvcTest` + `@WithMockUser` / `SecurityMockMvcRequestPostProcessors` | Security filter chain is part of the web slice |
| End-to-end wiring: controller → service → repository → DB, transactions, AOP | `@SpringBootTest` (sparingly) | The only slice that proves the whole graph assembles |
| Reactive endpoints | `@WebFluxTest` + `WebTestClient` | WebFlux equivalent of `@WebMvcTest` |

## Worked example

Task: "Add a test proving `POST /coupons/redeem` rejects an expired coupon with 422."

1. The 422 mapping lives in the controller/exception handler → web layer → `@WebMvcTest(CouponController.class)`.
2. Mock `CouponService` to throw `CouponExpiredException`; assert `status().isUnprocessableEntity()` and the error JSON field.
3. The expiry rule itself ("expired means `expiresAt` before now") is service logic → separate plain unit test on `CouponService` with a fixed `Clock`. Do not re-prove it through MockMvc.

## Anti-patterns to flag

- `@SpringBootTest` for a test that only checks one controller's status code — 10–30 s of context startup for a web-slice job.
- Mocking the repository in a `@DataJpaTest` — then nothing JPA-related is being tested.
- Asserting only `status().isOk()` with no body assertion on a response-shaping endpoint.
- A "test" with no assertions, or assertions on mock interactions only (`verify(...)` with no outcome check) where an outcome exists.
- `@MockBean` on a class that the slice does not load — silent no-op that looks like coverage.

## Output format

State: (1) chosen slice and why, (2) what to mock vs. keep real, (3) the one assertion that would catch the most likely regression, (4) any anti-pattern found in existing tests.

---

*Free lite skill by Brian Wang. The full versions — [Spring Boot Unit Test Generator](https://www.agensi.io/skills/spring-boot-unit-test-generator) (generates the tests; rehearsal: 36 tests caught all 8 planted bugs, 0 false positives) and [Spring Boot TDD Workflow](https://www.agensi.io/skills/spring-boot-tdd-workflow) (five-gate test-first process with a 0–100 gate checker) — are on Agensi and SkillPay （支付宝搜同名）. All paid skills in this line are rehearsal-verified before listing.*
