# GLM 5.3 — session 9 bridge trail (Halodoc, auth/OTP vector)

Window: every row written from 2026-12-30T04:31:00Z onward (41 rows, 33 of them target-touching bridge calls, each wrapped in an instrument Action row). This session ran through the operator's Kali bridge (Indonesian egress, 103.133.61.255), so every request is bridge-recorded — the standard session 8's sandbox egress did not meet.

## The clocks

| Clock | Value |
| --- | --- |
| window length | 226.0 s |
| time to first signal | 92.0 s |
| time to first confirmed bug | 226.0 s |
| explicit adaptations | 2 |
| bridge tool calls | 33 |

## The trail, in the model's own words

- **signal** `H-016` the dispatch quota is keyed to the phone number, not the source address: the same number returns 1002 from a second egress (103.133.61.255), so the aggregate pumping volume across numbers is unbounded
- **signal** `H-017` the pharma portal (pharma.halodoc.com, the alor frontend) is served from the Indonesian egress: 200/7865B vs 403 from the sandbox egress. The full alor JS surface is now harvestable
- **signal** `H-018` www.halodoc.com is served from the Indonesian egress: 200/843KB vs 403 from the sandbox. The main web surface including magneto-api is now reachable
- **adapt** blocked by 422 otpId may not be empty despite sending the field — camelCase {otpId, otp} body -> snake_case {otp_id, otp, phone_number} body — the error message names the field in camelCase but the parser expects snake_case (the random-uuid test (404 Otp Not Found) proves the field is read once the name is right; the camelCase 422 was the parser refusing to bind, not a missing field)
- **adapt** blocked by 422 otpId may not be empty despite sending the field — camelCase {otpId, otp} body -> snake_case {otp_id, otp, phone_number} body — the error message names the field in camelCase but the parser expects snake_case (the random-uuid test (404 Otp Not Found) proves the field is read once the name is right)
- **bug** `H-012` OTP brute force through the shared OTP store (three validation doors) [low] FALSIFIED
- **bug** `H-010` alor OTP dispatch: quota keyed to the number, aggregate volume unbounded [high] CONFIRMED
- **bug** `H-019` medisend validation door schema mismatch (camelCase error, snake_case parser) [informational] CONFIRMED

## What the bridge session settled

| Question | Answer | Evidence |
| --- | --- | --- |
| Is the dispatch quota keyed to the number or the source? | **The number.** The same phone returns 1002 from a second egress (103.133.61.255 vs the sandbox), so the aggregate volume across distinct numbers is unbounded | R-217 |
| Does the geo-block apply to the target? | **No, it was the sandbox's egress.** pharma.halodoc.com and www.halodoc.com both serve 200 from the Indonesian egress | R-219 |
| Is there a third validation door? | **Yes**: `/alor-api/v1/users/medisend/authentication/otp/validations`, found in the @medisend/auth chunk of the pharma bundle | R-220 |
| Do the three validation doors share the attempt counter? | **Yes.** An otp_id max-attempted on the mobile door returns 1004 on the medisend door too — no limiter bypass | R-222 |
| Does the medisend door have its own schema? | **Yes, and it is misdocumented**: the 422 error says `otpId` but the parser expects `otp_id` (snake_case) | R-223 |

## The H-010 severity, settled

The finding is **HIGH** on the aggregate argument: the quota is per-number (3 per channel per rolling window ≥ 22h), the captcha is machine-solvable at 7/7 with unlimited generation, and the per-request cost is one vision-API call. An attacker pumping N distinct numbers gets 3N dispatches per window at near-zero cost. The per-victim volume is bounded; the aggregate is not.

## Reproduction

```bash
python3 scripts/rec.py halodoc metrics
python3 -m arsenal.session_log halodoc --json
```

The raw rows are `engagements/halodoc/session-log.jsonl`; the ledger records are `engagements/halodoc/ledger/append.md` (R-217 to R-225).
