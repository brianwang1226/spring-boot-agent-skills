---
name: spring-boot-llm-waste-checklist
description: Use when reviewing a Spring Boot service that calls an LLM API (OpenAI, Anthropic, DeepSeek, Qwen, or compatible) and you want to find cost waste. Walks nine concrete waste patterns with a detection cue and a fix sketch for each.
---

# Spring Boot LLM Waste Checklist

Scan the codebase for each pattern. For every hit, report: file:line, estimated waste
mechanism (extra calls / extra tokens / pricier model), and the fix. Do not estimate
currency savings without token counts — report call/token multipliers instead.

## The nine patterns

1. **Duplicate calls for the same input** — the same prompt+input sent twice in one request flow (e.g., classify, then summarize the same text in two services). Fix: one call returning structured output, or memoize within the request.
2. **No cache on stable inputs** — embeddings or classifications of immutable content recomputed per request. Fix: cache keyed by content hash (`@Cacheable` with a hash key), TTL matched to content mutability.
3. **Oversized model for a small job** — flagship model used for classification, extraction, or routing. Fix: small model first, escalate only on low confidence.
4. **Unbounded retries** — retry loops with no cap or no backoff, multiplying cost during provider outages. Fix: max 2–3 attempts, exponential backoff with jitter, circuit breaker.
5. **Whole-document prompts** — entire files/threads stuffed into context when only a slice is needed. Fix: chunk + retrieve (RAG) or truncate with a summarization pass; measure tokens before/after.
6. **No `max_tokens` / unbounded generation** — responses allowed to ramble. Fix: set `max_tokens` to the real need; use structured/JSON output modes.
7. **Serial calls that could be parallel or batched** — N sequential calls in a loop over independent items. Fix: batch API where offered, or bounded parallelism with a semaphore.
8. **System prompt resent verbatim with no prompt caching** — long static system prompts on providers that support prompt caching, sent uncached every call. Fix: enable provider prompt caching; keep the static prefix byte-identical (a timestamp or UUID inside the system prompt breaks the cache on every request).
9. **No usage logging** — no record of model, tokens, or latency per call, so waste is invisible. Fix: log model + prompt/completion tokens + feature tag on every call; review weekly by feature.

## Worked example

Finding: `SummaryService.summarize()` calls the flagship model with the full 40k-token
thread and no `max_tokens`, once per page view, with a retry loop of 5 attempts.

- Patterns: #3 (flagship for summarization), #5 (whole thread), #6 (no cap), #4 (5 retries), #2 (same thread re-summarized per view).
- Fix sketch: cache by thread-version hash; send only new messages since last summary plus the prior summary; cap output at 500 tokens; retries ≤2 with backoff; route to the small model and escalate on parse failure.
- Expected effect: repeat views drop to ~0 calls; first-view input tokens drop by the truncated fraction. Verify with the usage log from pattern #9 before claiming savings.

## Output format

A table: pattern #, location, mechanism, fix, verification step. End with the single
highest-multiplier fix to do first.

---

*Free lite skill by Brian Wang. The full Spring Boot LLM Cost Audit — a scored audit (0–100) with a bundled scanner that finds these patterns automatically, estimates savings at your own provider rate, and ships its rehearsal (waste-planted sample scored 30/100 with 11 findings, clean sample 100/100) — is on [Agensi](https://www.agensi.io/skills/spring-boot-llm-cost-audit) and SkillPay （支付宝搜同名）.*
