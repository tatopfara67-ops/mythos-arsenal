#!/usr/bin/env python3
"""S7 phase17 — auth-boundary battery on customers.api.halodoc.com.

The flores SDK surface (from S6 APK statics) mapped endpoint-by-endpoint:
which paths exist (404 vs 4xx-app vs 5xx), which demand auth, which the
UA gate covers. Researcher UA per program policy. One request per cell."""
import json
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
import hunt7_lib as H  # noqa: E402

BASE = "https://customers.api.halodoc.com"
PATHS = [
    "/v1/authentication/otp/requests",
    "/v1/authentication/otp/requests?force_resend=true",
    "/v1/authentication/otp/validations",
    "/v1/authentication/otp/verifications",
    "/v1/authentication/otp/check",
    "/v1/authentication/tokens",
    "/v1/authentication/tokens/refresh",
    "/v1/authentication/refresh",
    "/v1/authentication/sessions",
    "/v1/authentication/logout",
    "/v1/authentication/pin",
    "/v1/users/me",
    "/v1/users",
    "/v1/devices",
    "/v1/authentication",
    "/v2/authentication/otp/requests",
    "/v2/authentication/otp/validations",
    "/v2/authentication/tokens",
    "/v2/users/authentication/otp/requests",
    "/v2/users/authentication/otp/validations",
    "/alor-api/v1/authentication/otp/requests",
    "/health",
    "/actuator/health",
]

H.think("phase17-auth-battery", "auth-boundary-mapper",
        "map the flores auth surface endpoint-by-endpoint with the researcher UA",
        "rule 6 (fingerprint before payload): the 404/401/403/405 pattern per "
        "path IS the route map; the S6 UA-gate hit only the OTP endpoint, so "
        "the gate's coverage is itself a hypothesis to falsify",
        next_action="GET+empty-JSON POST per path, classify each response")

out = {}
for p in PATHS:
    g = H.http(BASE + p, timeout=12, phase="phase17-auth-battery",
               skill="auth-boundary-mapper", decision=f"GET {p}",
               rationale="route-table fingerprint: 404=absent, 401/403/405=present+gated")
    po = H.http(BASE + p, method="POST", body="{}", timeout=12,
                headers={"Content-Type": "application/json"},
                phase="phase17-auth-battery", skill="auth-boundary-mapper",
                decision=f"POST {p} (empty json)",
                rationale="method-allowed fingerprint on the same path")
    out[p] = {"GET": (g["status"], g["body"][:90].replace("\n", " ")),
              "POST": (po["status"], po["body"][:90].replace("\n", " "))}
    print(f"{p:52s} G:{g['status']:>3} P:{po['status']:>3}  {po['body'][:70]!r}")

H.save_artifact("s7_auth_battery.json", json.dumps(out, indent=1))
print("\n-- non-404 cells --")
for p, v in out.items():
    if v["GET"][0] != 404 or v["POST"][0] != 404:
        print(f"  {p}: GET {v['GET']} POST {v['POST']}")
