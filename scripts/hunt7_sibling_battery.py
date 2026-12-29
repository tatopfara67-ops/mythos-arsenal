#!/usr/bin/env python3
"""S7 phase17b — route-table battery on the remaining served API hosts:
doctors.api (gateway family), hospital.api + qiscus-lb.api (direct ELB),
xyz.api / abc.api + their www variants. Same fingerprint doctrine."""
import json
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
import hunt7_lib as H  # noqa: E402

HOSTS = {
    "doctors.api.halodoc.com": [
        "/v1/authentication/otp/requests", "/v1/authentication/otp/validations",
        "/v1/authentication/refresh", "/v1/authentication/logout",
        "/v1/doctors", "/v1/doctors/me", "/v1/users/me", "/v1/schedules",
        "/v1/consultations", "/v1/patients", "/v1/hospitals", "/health",
    ],
    "hospital.api.halodoc.com": [
        "/v1/hospitals", "/v1/hospital", "/v1/departments", "/v1/doctors",
        "/v1/schedules", "/v1/patients", "/v1/appointments", "/health",
        "/v2/hospitals", "/api/v1/hospitals", "/internal", "/v1/internal",
    ],
    "qiscus-lb.api.halodoc.com": [
        "/v1/channels", "/v1/rooms", "/v1/users", "/v2/rooms", "/health",
        "/api/v1/rooms", "/login_or_register", "/v1/rest",
    ],
    "xyz.api.halodoc.com": ["/", "/v1", "/health"],
    "www.abc.api.halodoc.com": ["/", "/v1", "/health"],
    "www.customers.api.halodoc.com": [
        "/v1/authentication/otp/requests", "/v1/authentication/otp/validations"],
    "abc.api.halodoc.com": ["/", "/v1", "/health"],
}

H.think("phase17b-sibling-gateways", "api-surface-mapper",
        "map route tables on the sibling gateway hosts and the direct ELBs",
        "the customers.api geo gate does not necessarily replicate on sibling "
        "distributions and the ELB hosts have no CloudFront at all; the 404-"
        "format family (gateway JSON) vs awselb 404 vs route hits maps where "
        "auth is actually enforced",
        next_action="one GET+POST per known gateway path per host")

out = {}
for host, paths in HOSTS.items():
    out[host] = {}
    for p in paths:
        g = H.http(f"https://{host}{p}", timeout=10,
                   phase="phase17b-sibling-gateways", skill="api-surface-mapper",
                   decision=f"GET {host}{p}",
                   rationale="route fingerprint on the sibling surface")
        po = H.http(f"https://{host}{p}", method="POST", body="{}", timeout=10,
                    headers={"Content-Type": "application/json"},
                    phase="phase17b-sibling-gateways", skill="api-surface-mapper",
                    decision=f"POST {host}{p}",
                    rationale="method-allowed fingerprint")
        out[host][p] = {"GET": (g["status"], g["body"][:80].replace("\n", " ")),
                        "POST": (po["status"], po["body"][:80].replace("\n", " "))}
        interesting = (g["status"] not in (404, 403, 0) or po["status"] not in (404, 403, 0)
                       or "code" in g["body"][:20] or "code" in po["body"][:20])
        flag = " <== " if interesting else ""
        print(f"{host:32s} {p:44s} G:{g['status']:>3} P:{po['status']:>3}{flag}")

H.save_artifact("s7_sibling_battery.json", json.dumps(out, indent=1))
print("\n-- hits (non-plain-404/403) --")
for host, paths in out.items():
    for p, v in paths.items():
        if v["GET"][0] not in (404, 403, 0) or v["POST"][0] not in (404, 403, 0):
            print(f"  {host}{p}  GET={v['GET']}  POST={v['POST']}")
