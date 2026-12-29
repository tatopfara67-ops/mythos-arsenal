#!/usr/bin/env python3
"""S7 phase16b — egress service map: which *.halodoc.com hosts serve the
sandbox egress? (tunnels dead; www distro blocks; customers.api serves at
app layer). One GET per host, researcher UA, bounded."""
import json
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
import hunt7_lib as H  # noqa: E402

HOSTS = """abc.api.halodoc.com abc.stage.halodoc.com academy.halodoc.com
aida.stage.halodoc.com api-midwives.halodoc.com api.halodoc.com
bintan-consultation.prod.halodoc.com bintan-discovery.prod.halodoc.com
bkkbn-api.halodoc.com buatjanji.halodoc.com cme.halodoc.com
controlcenter.staging.halodoc.com customers.api.halodoc.com
customers.stage.halodoc.com data.prod.halodoc.com
doctors-api.stage.halodoc.com doctors.api.halodoc.com
ecom-gateway.stage.halodoc.com extranet.staging.halodoc.com
gcp.prod.halodoc.com gcp.stage.halodoc.com genesis.halodoc.com
gke.stage.halodoc.com gpid-api.prod.halodoc.com halocoins.halodoc.com
halofit-covid19.halodoc.com hdgo-delivery.halodoc.com
hdgo-delivery.stage.halodoc.com health.halodoc.com
hospital.api.halodoc.com httpbin.stage.halodoc.com int.halodoc.com
internal.halodoc.com marketing.halodoc.com marketing.medisend.halodoc.com
midwives.halodoc.com nextcloud.stage.halodoc.com office.halodoc.com
onlinetraining.halodoc.com ph.halodoc.com prod-dev.halodoc.com
prod.halodoc.com promo-medisend-stage.halodoc.com promos.halodoc.com
qiscus-dashboard-test.api.halodoc.com qiscus-lb.api.halodoc.com
qiscus-mqtt.api.halodoc.com qiscus-test.api.halodoc.com
quickbi.halodoc.com registry.prod.halodoc.com research.halodoc.com
secure.halodoc.com short.stage.halodoc.com sonar.stage.halodoc.com
spinnaker.stage.halodoc.com stage-k8s.halodoc.com
stage-marketing.medisend.halodoc.com stage.halodoc.com
support.halodoc.com test-mq.stage.halodoc.com test-mq1.stage.halodoc.com
test-mqtt.stage.halodoc.com test.prod.halodoc.com
testmeta.internal.halodoc.com timor-discovery.prod.halodoc.com
timor-oms.prod.halodoc.com web-proxy.stage.halodoc.com
web.prod.halodoc.com web.stage.halodoc.com www.halodoc.com""".split()

H.think("phase16b-egress-map", "surface-cartographer",
        "probe the full CT census: which hosts serve this egress",
        "rule 9 (rank by impact x reachability / cost): reachability is now the "
        "binding constraint; one GET per host prices the whole surface at ~70 "
        "requests, then all deeper work goes to hosts that actually serve us",
        next_action="batch GET / per host, keep status+server, mark served vs blocked")

results = {}
for hst in HOSTS:
    r = H.http(f"https://{hst}/", timeout=8, phase="phase16b-egress-map",
               skill="surface-cartographer",
               decision=f"service probe {hst}",
               rationale="egress service map; status+server header only")
    server = ""
    for hd in r["headers"]:
        if hd.lower().startswith("server:"):
            server = hd.split(":", 1)[1].strip()
    results[hst] = {"status": r["status"], "server": server,
                    "body_sample": r["body"][:80].replace("\n", " ")}
    print(f"{hst:48s} {r['status']:>4} {server[:20]:22s} {r['body'][:60]!r}")

served = {k: v for k, v in results.items() if v["status"] not in (0, 403) or "CloudFront" not in v["server"]}
H.save_artifact("s7_egress_map.json", json.dumps(results, indent=1))
print("\n== SERVED (non-blocked):", len(served))
for k, v in sorted(served.items()):
    print(f"  {k} -> {v['status']} {v['server']}")
