from pathlib import Path
import json, hashlib, re, sys, tomllib
root=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(entries, base):
    for e in entries:
        p=base/e["path"]
        if not p.is_file() or p.stat().st_size!=e["bytes"] or sha(p)!=e["sha256"]:
            raise SystemExit("Missing or changed: "+str(p))
lock=json.loads((root/"SKILL_LOCK.json").read_text())
assert len(lock["skills"])==lock["skill_count"]
names=set()
for s in lock["skills"]:
    n=s["name"]; assert n not in names;names.add(n)
    folder=root/".agents/skills"/n
    check(s["files"],folder)
    assert re.search(r"(?m)^name: "+re.escape(n)+r"$",(folder/"SKILL.md").read_text()),n
assert names=={x.parent.name for x in (root/".agents/skills").glob("*/SKILL.md")}
for p in (root/".codex").rglob("*.toml"): tomllib.loads(p.read_text())
manifest=json.loads((root/"MANIFEST.json").read_text());check(manifest["files"],root)
route=json.loads((root/"ROLE_SKILL_MAP.json").read_text())
assert route["version"]=="1.4.2" and route["source_skill_version"]==lock["version"]=="1.4.1"
roles={r["role_id"]:r for r in route["roles"]}
actual={p.stem for p in (root/".codex/agents").glob("*.toml")}
assert set(roles)==actual|{"lead"}
assert set(roles)=={p.parent.name for p in (root/"agents").glob("*/AGENT.md")}
routing=(root/"AGENT_SKILL_ROUTING.md").read_text()
for rid,r in roles.items():
    primary=r["primary"];conditional=r["conditional"];allskills=set(primary+conditional)
    assert allskills<=names and not set(primary)&set(conditional),rid
    assert len(allskills)==len(primary)+len(conditional),rid
    assert all(set(s.split(" / "))<=allskills for s,t in r["triggers"]),rid
    assert r["agent_md"]==f"agents/{rid}/AGENT.md"
    card=(root/r["agent_md"]).read_text()
    assert all(("$"+name) in card and ("$"+name) in routing for name in allskills),rid
    if rid!="lead":
        cfg=tomllib.loads((root/".codex/agents"/(rid+".toml")).read_text())
        assert cfg["name"]==rid
        ins=cfg["developer_instructions"]
        assert r["agent_md"] in ins and all("$"+name in ins for name in allskills),rid
assert {"frontend-design","impeccable","differential-review","audit-website"}<=names
assert "improve-codebase-architecture" not in names
assert "superpowers" in roles["lead"]["conditional"] and "superpowers" in names
assert any(k=="superpowers" for k,v in roles["lead"]["triggers"])
assert "$superpowers" in (root/"agents/lead/AGENT.md").read_text()
assert "$superpowers" in routing
assert "Superpowers" in (root/"PROJECT_INSTRUCTIONS.md").read_text()
assert "$superpowers" in (root/"CHATGPT_KNOWLEDGE.md").read_text()
assert manifest["version"]=="1.4.2"
actual_files={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts and "__pycache__" not in p.relative_to(root).parts}
assert actual_files=={e["path"] for e in manifest["files"]}|{"MANIFEST.json"}
print(f"PASS: {len(roles)} role contracts and aligned skill pools; all role skill names bundled.")
print(f"PASS: {len(names)} actual SKILL.md entries, {len(manifest['files'])} hashed package files; TOML parsed (not a runtime/model/MCP test).")

# Generated native Antigravity headers are JSON scalar values within valid YAML. No extra dependency needed.
native=root/".agents/agents"
assert {p.stem for p in native.glob("*.md")}=={r["antigravity_name"] for r in roles.values()}
for rid,r in roles.items():
    p=native/(r["antigravity_name"]+".md")
    start,header,body=p.read_text().split("---",2)
    assert not start.strip()
    d={k:json.loads(v.strip()) for k,v in (l.split(":",1) for l in header.strip().splitlines())}
    assert d["name"]==r["antigravity_name"] and d["description"]
    assert d["model"]==r["antigravity_model"]==("pro" if rid in ("lead","product_manager","software_architect") else "flash")
    assert d["mainAgent"]==(rid=="lead") and d["subagent"]==(rid!="lead")
    assert d["commandExecutionPolicy"]=="sandbox"
    assert r["agent_md"] in body
    assert all("$"+name in body for name in r["primary"]+r["conditional"])
    assert "tools" not in d and "skills" not in d
print(f"PASS: {len(roles)} Antigravity native definitions; selective skill routing; offline only.")

assert "apple-design" in names
assert all("apple-design" in roles[r]["conditional"] for r in roles if r in {"ui_ux_designer","frontend_developer","frontend_engineer","qa_engineer","qa_security","motion_designer"})

assert all(r["antigravity_effort_target"]=="medium" and r["antigravity_preferred_model"]==("Gemini Neon" if rid=="lead" else "Gemini Carbon" if rid in {"product_manager","software_architect"} else "Gemini Helium") for rid,r in roles.items())
print("PASS: Antigravity current model targets and native tiers; live resolution not tested.")
