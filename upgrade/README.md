# META BRAIN UPGRADE PACK — Mythos Arsenal

Upgrades every skill in the bugbounty-skill-bundle so the whole arsenal adopts the
human meta brain: same cognitive pipeline, same anti-pattern gates, same epistemic
contracts, same session ledger — across all 86 skills.

## What this pack does

1. Installs `mythos-meta-brain` as skill `00-meta-brain` (loads first, sorts first).
2. Injects into every `skills/*/SKILL.md`:
   - a **META BRAIN BINDING** block (category-adaptive: lead mental models + lethal
     anti-patterns per skill category),
   - a **META BRAIN SESSION GATE** (no skill closes without the verdict ledger).
3. Creates `.pre-metabrain` backups; injection is idempotent (marker-tagged).

## Install (on the Kali host)

```bash
# 1. install the brain itself (already done if you see skills/00-meta-brain/)
# 2. bind all skills
python3 inject_meta_brain.py --skills-dir /home/qori/bugbounty-skill-bundle/skills
# 3. reload skills into the bridge
curl -s -X POST -H "X-Bridge-Token: <token>" -H 'Content-Type: application/json' \
  -d '{"tool":"skill_sync_now","args":{}}' https://<tunnel>/api/call
# 4. verify
curl -s -H "X-Bridge-Token: <token>" https://<tunnel>/api/health
```

## Safety

- `--dry-run` previews every change without writing.
- `--restore` rolls every skill back from its `.pre-metabrain` backup.
- Re-running skips already-bound skills (marker `<!-- META-BRAIN-BINDING v1.0 -->`).
- No skill step is rewritten: bindings are additive blocks. The brain overrides only
  where epistemics conflict (anti-patterns > contracts > domain steps).

## Files

- `inject_meta_brain.py` — the injector (pure stdlib, Python 3.7+).
- `../mythos-meta-brain/` — the brain itself (SKILL.md + 3 references).
