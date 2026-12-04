#!/usr/bin/env python3
"""
context-memory-bridge — Fleet-wide sanitized context, memory, MO, SOP,
Master Task List, and operating-state backend bridge for GbotAR0 & all bots.
Write-forward only. Zero secrets / zero private PII on public GitHub.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DUMPS_DIR = REPO_ROOT / "dumps"
LEDGER_PATH = REPO_ROOT / "ledger" / "cosmos_chain.jsonl"

SECRET_PATTERNS = [
    (r"ghp_[A-Za-z0-9]{20,}", "GITHUB_PAT"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GITHUB_FINE_PAT"),
    (r"sk-[A-Za-z0-9\-_]{20,}", "OPENAI_OR_API_KEY"),
    (r"xox[baprs]-[A-Za-z0-9\-]{10,}", "SLACK_TOKEN"),
    (r"AKIA[0-9A-Z]{16}", "AWS_ACCESS_KEY"),
    (r"AIza[0-9A-Za-z\-_]{35}", "GOOGLE_API_KEY"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "PRIVATE_KEY_HEADER"),
]

PII_REDACT_PATTERNS = [
    (re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),
    (re.compile(r"\b(?:\+?1[\s.\-]?)?\(?\d{3}\)?[\s.\-]?\d{3}[\s.\-]?\d{4}\b"), "[REDACTED_PHONE]"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "[REDACTED_TOKEN]"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "[REDACTED_TOKEN]"),
    (re.compile(r"sk-[A-Za-z0-9\-_]{20,}"), "[REDACTED_KEY]"),
    (re.compile(r"xox[baprs]-[A-Za-z0-9\-]{10,}"), "[REDACTED_TOKEN]"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "[REDACTED_AWS_KEY]"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{35}"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "[REDACTED_PRIVATE_KEY]"),
]

# Private family-law / sensitive personal keywords excluded from public bridge dumps
PRIVATE_LINE_FILTERS = [
    "delacruz v.", "de la crux", "tricia dare", "christine stevens",
    "joy dominick", "parentsquare", "pleasant lake", "iop-enrollment",
    "megan zueta", "karolyna santoyo", "brittany gail", "easterseals",
    "trinity care", "henry ford", "charlie health", "custody", "co-parenting",
]


def detect_roots():
    home = pathlib.Path.home()
    candidates = [
        (pathlib.Path("/workspace/GbotAR0"), pathlib.Path("/workspace/bot-repos"), pathlib.Path("/workspace/chaucer")),
        (home / "Desktop" / "GbotAR0", home / "Desktop" / "bot-repos", home / "Desktop" / "Chaucer"),
    ]
    for g, b, c in candidates:
        if g.exists():
            return g, b, c
    return candidates[0]


def scrub(text: str) -> str:
    cleaned_lines = []
    for line in text.splitlines():
        low = line.lower()
        if any(k in low for k in PRIVATE_LINE_FILTERS):
            continue
        for pat, repl in PII_REDACT_PATTERNS:
            line = pat.sub(repl, line)
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines)


def git_head(path: pathlib.Path) -> str:
    if not (path / ".git").exists():
        return "no-git"
    try:
        return subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL, text=True
        ).strip()
    except Exception:
        return "unknown"


def read_ledger_tip(path: pathlib.Path):
    candidates = [
        path / "ledger" / "cosmos_chain.jsonl",
        path / "realtime" / "ledger" / "cosmos_chain.jsonl",
    ]
    for lp in candidates:
        if lp.exists():
            lines = [l for l in lp.read_text(errors="ignore").splitlines() if l.strip()]
            if not lines:
                continue
            try:
                last = json.loads(lines[-1])
                return {
                    "chain_id": last.get("chain_id", lp.parent.parent.name),
                    "height": last.get("height", len(lines) - 1),
                    "blocks": len(lines),
                    "tip": str(last.get("hash", ""))[:12],
                }
            except Exception:
                return {"blocks": len(lines), "tip": "parse-err"}
    return None


def read_safe(path: pathlib.Path, max_chars: int = 16000) -> str:
    if not path.exists() or not path.is_file():
        return ""
    txt = path.read_text(errors="ignore")
    txt = scrub(txt)
    if len(txt) > max_chars:
        txt = txt[:max_chars] + f"\n\n... [truncated at {max_chars} chars; see source file]"
    return txt.strip()


def refresh():
    DUMPS_DIR.mkdir(parents=True, exist_ok=True)
    gbot_root, bot_repos_root, chaucer_root = detect_roots()
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # 1. Modus Operandi Unified
    mo_sections = [f"# Unified Modus Operandi (MO)\n\nGenerated: `{now_utc}`\nSource roots: `GbotAR0` (`{git_head(gbot_root)}`), `bot-repos/*`\n"]
    mo_files = [
        ("GbotAR0 / SOP-AppCreationModusOperandi.md", gbot_root / "SOP-AppCreationModusOperandi.md"),
        ("GbotAR0 / apps/master-task-list/modus-operandi.md", gbot_root / "apps" / "master-task-list" / "modus-operandi.md"),
    ]
    if bot_repos_root.exists():
        for repo in sorted(bot_repos_root.iterdir()):
            if not repo.is_dir() or repo.name.startswith(".") or repo.name == "context-memory-bridge":
                continue
            for fname in ("MODUS_OPERANDI.md", "MODUS-OPERANDI.md", "INSTRUCTIONS.md"):
                f = repo / fname
                if f.exists():
                    mo_files.append((f"bot-repos/{repo.name}/{fname}", f))
    for label, fp in mo_files:
        body = read_safe(fp, max_chars=8000)
        if body:
            mo_sections.append(f"## {label}\n\n{body}\n")
    (DUMPS_DIR / "MODUS-OPERANDI-UNIFIED.md").write_text("\n---\n\n".join(mo_sections) + "\n")

    # 2. SOPs Unified
    sop_sections = [f"# Unified Standing SOPs\n\nGenerated: `{now_utc}`\n"]
    sop_files = []
    for fp in sorted(gbot_root.glob("SOP-*.md")):
        sop_files.append((f"GbotAR0/{fp.name}", fp))
    mtl_sops = gbot_root / "apps" / "master-task-list" / "sops.md"
    if mtl_sops.exists():
        sop_files.append(("GbotAR0/apps/master-task-list/sops.md", mtl_sops))
    if bot_repos_root.exists():
        for repo in sorted(bot_repos_root.iterdir()):
            if not repo.is_dir() or repo.name.startswith(".") or repo.name == "context-memory-bridge":
                continue
            for cand in (repo / "SOP.md", repo / "docs" / "SOP-ELEVENLABS-VOICE.md"):
                if cand.exists():
                    sop_files.append((f"bot-repos/{repo.name}/{cand.relative_to(repo)}", cand))
    for label, fp in sop_files:
        body = read_safe(fp, max_chars=6000)
        if body:
            sop_sections.append(f"## {label}\n\n{body}\n")
    (DUMPS_DIR / "SOPS-UNIFIED.md").write_text("\n---\n\n".join(sop_sections) + "\n")

    # 3. Master Task List Unified
    mtl_md_parts = [f"# Unified Master Task List\n\nGenerated: `{now_utc}`\n"]
    mtl_json = {"generated_at": now_utc, "hub_master_task_list": "GbotAR0/apps/master-task-list/MASTER-TASK-LIST.md", "bot_tasks": {}}
    hub_mtl = gbot_root / "apps" / "master-task-list" / "MASTER-TASK-LIST.md"
    if hub_mtl.exists():
        mtl_md_parts.append("## GbotAR0 Hub Master Task List\n\n" + read_safe(hub_mtl, max_chars=24000))
    if bot_repos_root.exists():
        for repo in sorted(bot_repos_root.iterdir()):
            if not repo.is_dir() or repo.name.startswith(".") or repo.name == "context-memory-bridge":
                continue
            tj = repo / "TASKS.json"
            if tj.exists():
                try:
                    raw_j = json.loads(scrub(tj.read_text(errors="ignore")))
                    mtl_json["bot_tasks"][repo.name] = raw_j
                except Exception:
                    mtl_json["bot_tasks"][repo.name] = {"note": "present (non-strict json after scrub)"}
            tm = repo / "MASTER_TASK_LIST.md"
            if tm.exists():
                mtl_md_parts.append(f"## bot-repos/{repo.name}/MASTER_TASK_LIST.md\n\n" + read_safe(tm, max_chars=6000))
    (DUMPS_DIR / "MASTER-TASK-LIST-UNIFIED.md").write_text("\n---\n\n".join(mtl_md_parts) + "\n")
    (DUMPS_DIR / "master-task-list-unified.json").write_text(json.dumps(mtl_json, indent=2) + "\n")

    # 4. How We Operate
    operating_model = {
        "generated_at": now_utc,
        "hosts": [
            {"name": "Mac Studio", "role": "Canonical GitHub push host, iCloud Drive host, heavy photo/video/REGEX (M5 Ultra 94 GB RAM)"},
            {"name": "Mac Mini", "role": "Live panes, Messages, Aphorisms-Reels, GbotAR0 mirror (24 GB M5; hard 5 GB free-disk floor)"},
            {"name": "MacBook Air", "role": "Light work, backup mirror, background shell, Claude CLI (8 GB)"},
            {"name": "Box (Linux)", "role": "Shared persistent Linux computer for all Grok Bot agents (/workspace, per-agent desktops)"},
        ],
        "standing_pillars": [
            "SOP-OllamaDefault: Route autonomous/local GbotAR0 and Chaucer execution through local Ollama (http://127.0.0.1:11434) by default.",
            "SOP-AppCreationModusOperandi: Master Task List is single creation basis; BioLama playable structure (run.exe + playcard.json + TASKS.json + ledger); public GitHub tree branching from hub; active Discernment Protocol.",
            "SOP-ElevenLabs-Voice-Standard: All videos and podcasts across all apps/hosts use ElevenLabs AI (Creator tier) via Chrome, female or male voices in French or English as specified.",
            "Cosmos Double-Ledger: Every real action logged twice with shared actionId (action + dated one-sentence summary). Report ledgers as VALID (hash-verified); reserve LIVE strictly for end-to-end verified running services.",
            "Claude Backend Bridge: Claude Code hooks (UserPromptSubmit, PostToolUse, Stop) write-forward to 00-Olympus/bridge/claude-actions.jsonl and claude-backend.json across all 4 hosts.",
            "iCloud Delta-Sync: GbotAR0/apps/icloud-sync-app (sync_icloud.py) delta-syncs all apps/sub-apps to iCloud Drive write-forward only, zero deletions.",
            "SOP-GitArchitecture: Rhizomic GitHub tree; GbotAR0 (public hub) and AGNG2 (private, quarantined legacy tokens/keys) never merge histories; zero deletions, zero force-push; never touch AG_NG_GITHUB_TOKEN.",
            "SOP-Parallelism / SOP-Sequentialism / SOP-WorkStealing: 4-6 concurrent workstream cap, disjoint paths in parallel, overlapping paths/delete-after-upload strictly sequential, idle agents may steal non-conflicting tail tasks logged in GbotQ1.",
            "SOP-NativeMCP-BrowserFallback: Prefer native MCP connectors; fall back to Chrome/Safari when no MCP connector exists.",
            "Privacy Boundary: Zero PII, zero credentials/tokens, zero private family/legal content in any public GitHub repo.",
        ],
    }
    (DUMPS_DIR / "operating-model.json").write_text(json.dumps(operating_model, indent=2) + "\n")
    how_md = [
        f"# How We Operate\n\nGenerated: `{now_utc}`\n",
        "## 4-Host Architecture\n",
        *[f"- **{h['name']}:** {h['role']}" for h in operating_model["hosts"]],
        "\n## Standing Operating Pillars\n",
        *[f"- {p}" for p in operating_model["standing_pillars"]],
    ]
    (DUMPS_DIR / "HOW-WE-OPERATE.md").write_text("\n".join(how_md) + "\n")

    # 5. What Is Being Operated (Live Fleet Inventory)
    gbot_apps = sorted([p.name for p in (gbot_root / "apps").iterdir() if p.is_dir()]) if (gbot_root / "apps").exists() else []
    bot_repos_inv = []
    if bot_repos_root.exists():
        for repo in sorted(bot_repos_root.iterdir()):
            if not repo.is_dir() or repo.name.startswith("."):
                continue
            pc = repo / "playcard.json"
            pc_summary = None
            if pc.exists():
                try:
                    pcd = json.loads(pc.read_text(errors="ignore"))
                    pc_summary = {
                        "bot": pcd.get("bot"),
                        "owner_commands": len(pcd.get("owner_commands", [])),
                        "bot_commands": len(pcd.get("bot_commands", [])),
                    }
                except Exception:
                    pc_summary = {"error": "unparseable"}
            bot_repos_inv.append({
                "name": repo.name,
                "github_url": f"https://github.com/de0la0cruz/{repo.name}",
                "head": git_head(repo),
                "ledger": read_ledger_tip(repo),
                "playcard": pc_summary,
            })

    rhizome_bridge = {}
    rb_path = gbot_root / "00-Olympus" / "bridge" / "RHIZOME-BRIDGE.json"
    if rb_path.exists():
        try:
            rhizome_bridge = json.loads(scrub(rb_path.read_text(errors="ignore")))
        except Exception:
            rhizome_bridge = {"note": "present"}

    hub_index = {}
    hi_path = gbot_root / "apps" / "room-playcard" / "hub-index.json"
    if hi_path.exists():
        try:
            hub_index = json.loads(scrub(hi_path.read_text(errors="ignore")))
        except Exception:
            hub_index = {"note": "present"}

    bot_lanes = [
        {"name": "GbotAR0 · Agentastic Relay", "role": "Executive Grok Bot operative hub & relay across 4 hosts, GitHub push/sync, RHIZOME-BRIDGE, Olympus, and iCloud delta-sync"},
        {"name": "GbotS1 · Status Monitor", "role": "Read-only live status observer and Library Page status board maintainer"},
        {"name": "GbotQ1 · Queue Manager", "role": "Read-only task-queue manager (4-6 concurrent workstream cap, parallelism/sequentialism/work-stealing)"},
        {"name": "REGEX (GbotR1)", "role": "CERG-R(ASe)LDLOMLAN stewardship & WRITE_FORWARD pen on Mini"},
        {"name": "AGNG2 Maintainer", "role": "Canonical private AGNG2 repo maintainer (4-host PARITY, agng2-ledger-1) + public agng2-maintainer pointer"},
        {"name": "Latest in AI (GbotL1)", "role": "Primary-source frontier AI tracker + antigod-notgod-rhizombics-podcast"},
        {"name": "pornotheologist", "role": "Social media bot for X @pornotheologist (public reads, long-form drafts, never posts unasked)"},
        {"name": "Voice Memo Bot", "role": "Dedicated voice-memo & video posting lane (voice-memo-bot + edgars-life-feed across 8 platforms)"},
        {"name": "EMAIL", "role": "Email & calendar operations lane (apps/email-calendar-ops)"},
        {"name": "Fotos - Fam", "role": "Family photo/art SOPs (Pap-SOP, Erick-SOP, Mom-SOP) + fotos-fam repo"},
        {"name": "Private Family Lane", "role": "Private lane (strictly private boundary; excluded from public GitHub dumps)"},
    ]

    group_chats = [
        {"name": "Room 1 (Ops & Publishing)", "members": ["GbotAR0", "EMAIL", "Voice Memo Bot", "GbotQ1", "GbotS1", "AGNG2 Maintainer"]},
        {"name": "Room 2 (Core Relay & Social)", "members": ["GbotAR0", "Latest in AI", "AGNG2 Maintainer", "REGEX", "pornotheologist", "Fotos - Fam"]},
        {"name": "Room 3 (Fleet Coordination)", "members": ["GbotAR0", "GbotS1", "GbotQ1", "REGEX", "Fotos - Fam", "Private Family Lane"]},
        {"name": "Room 4 (Relay + REGEX)", "members": ["GbotAR0", "REGEX"]},
        {"name": "Room 5 (AI + Relay + REGEX)", "members": ["Latest in AI", "GbotAR0", "REGEX"]},
    ]

    fleet_inv = {
        "generated_at": now_utc,
        "gbotar0_head": git_head(gbot_root),
        "gbotar0_apps_count": len(gbot_apps),
        "gbotar0_apps": gbot_apps,
        "bot_repos_count": len(bot_repos_inv),
        "bot_repos": bot_repos_inv,
        "bot_lanes": bot_lanes,
        "group_chats": group_chats,
        "hub_index_count": hub_index.get("count", 0),
        "chaucer_present": chaucer_root.exists(),
    }
    (DUMPS_DIR / "fleet-inventory.json").write_text(json.dumps(fleet_inv, indent=2) + "\n")

    what_md = [
        f"# What Is Being Operated (Fleet Inventory)\n\nGenerated: `{now_utc}`\n",
        f"- **Hub repo:** `de0la0cruz/GbotAR0` (`{fleet_inv['gbotar0_head']}`, {len(gbot_apps)} sub-apps)",
        f"- **Public bot repos:** {len(bot_repos_inv)} repos under `de0la0cruz/*`",
        f"- **Registered playcards (`hub-index.json`):** {fleet_inv['hub_index_count']}",
        "\n## Active Bot Lanes (11)\n",
        *[f"- **{b['name']}:** {b['role']}" for b in bot_lanes],
        "\n## Active Group Chats (5)\n",
        *[f"- **{g['name']}:** {', '.join(g['members'])}" for g in group_chats],
        "\n## Public Bot Repos & Ledgers\n",
        *[
            f"- **[{r['name']}]({r['github_url']})** — HEAD `{r['head']}`"
            + (f", ledger `{r['ledger'].get('chain_id')}` h{r['ledger'].get('height')} tip `{r['ledger'].get('tip')}`" if r['ledger'] else "")
            for r in bot_repos_inv
        ],
        "\n## GbotAR0 Sub-Apps\n",
        ", ".join(f"`{a}`" for a in gbot_apps),
    ]
    (DUMPS_DIR / "WHAT-IS-OPERATED.md").write_text("\n".join(what_md) + "\n")

    # 6. Sanitized Bot & Room Context/Memory Dump
    ctx_md = [f"# Bot & Group Chat Context / Memory Dump (Sanitized)\n\nGenerated: `{now_utc}`\n\n> Strict privacy gate applied: zero secrets, zero credentials, zero private PII or private family/legal records.\n"]
    ctx_json = {"generated_at": now_utc, "bots": {}, "rhizome_bridge_keys": list(rhizome_bridge.keys())}
    if bot_repos_root.exists():
        for repo in sorted(bot_repos_root.iterdir()):
            if not repo.is_dir() or repo.name.startswith(".") or repo.name == "context-memory-bridge":
                continue
            bot_rec = {"head": git_head(repo), "files": {}}
            for fname in ("MEMORY.md", "CONTEXT_DUMP.md", "CONTEXT-FORK.md", "README.md"):
                fp = repo / fname
                if fp.exists():
                    content = read_safe(fp, max_chars=4000)
                    if content:
                        bot_rec["files"][fname] = content
                        ctx_md.append(f"## {repo.name} / {fname}\n\n{content}\n")
            ctx_json["bots"][repo.name] = bot_rec
    (DUMPS_DIR / "BOT-AND-ROOM-CONTEXT.md").write_text("\n---\n\n".join(ctx_md) + "\n")
    (DUMPS_DIR / "bot-and-room-context.json").write_text(json.dumps(ctx_json, indent=2) + "\n")

    # 7. Master Index Manifest
    index = {
        "schema": "gbotar0.context-memory-bridge/v1",
        "generated_at": now_utc,
        "repo": "https://github.com/de0la0cruz/context-memory-bridge",
        "raw_base": "https://raw.githubusercontent.com/de0la0cruz/context-memory-bridge/main/dumps/",
        "dumps": {},
    }
    for fp in sorted(DUMPS_DIR.iterdir()):
        if fp.is_file() and fp.name != "INDEX.json":
            data = fp.read_bytes()
            index["dumps"][fp.name] = {
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "raw_url": index["raw_base"] + fp.name,
            }
    (DUMPS_DIR / "INDEX.json").write_text(json.dumps(index, indent=2) + "\n")
    print(f"REFRESH OK: {len(index['dumps'])} dump files generated in {DUMPS_DIR}")


def scan():
    findings = []
    for fp in sorted(REPO_ROOT.rglob("*")):
        if not fp.is_file() or ".git" in fp.parts or fp.name == "bridge_dump.py":
            continue
        txt = fp.read_text(errors="ignore")
        low = txt.lower()
        for pat, label in SECRET_PATTERNS:
            if re.search(pat, txt):
                findings.append(f"SECRET({label}): {fp.relative_to(REPO_ROOT)}")
        for kw in PRIVATE_LINE_FILTERS:
            if kw in low:
                findings.append(f"PRIVATE_BOUNDARY({kw}): {fp.relative_to(REPO_ROOT)}")
    if findings:
        print("SCAN FAILED:")
        for f in findings:
            print(" -", f)
        sys.exit(1)
    print("SCAN CLEAN: 0 secrets, 0 private-boundary findings")


def verify_ledger():
    if not LEDGER_PATH.exists():
        print("LEDGER MISSING")
        sys.exit(1)
    lines = [l for l in LEDGER_PATH.read_text().splitlines() if l.strip()]
    prev = "0" * 64
    for i, raw in enumerate(lines):
        obj = json.loads(raw)
        assert obj["height"] == i, f"height mismatch at {i}"
        assert obj["prev_hash"] == prev, f"prev_hash mismatch at {i}"
        h = obj.pop("hash")
        calc = hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()
        assert h == calc, f"hash mismatch at {i}"
        prev = h
    print(f"LEDGER VALID height={len(lines)-1} blocks={len(lines)} tip={prev[:12]}")


def read_section(section: str):
    mapping = {
        "mo": "MODUS-OPERANDI-UNIFIED.md",
        "sops": "SOPS-UNIFIED.md",
        "tasks": "MASTER-TASK-LIST-UNIFIED.md",
        "how": "HOW-WE-OPERATE.md",
        "what": "WHAT-IS-OPERATED.md",
        "context": "BOT-AND-ROOM-CONTEXT.md",
        "index": "INDEX.json",
    }
    if section == "all":
        for k, fn in mapping.items():
            p = DUMPS_DIR / fn
            print(f"=== {k.upper()} ({fn}, {p.stat().st_size if p.exists() else 0} bytes) ===")
        return
    fn = mapping.get(section)
    if not fn:
        print(f"Unknown section '{section}'. Choose from: {', '.join(mapping.keys())}, all")
        sys.exit(1)
    p = DUMPS_DIR / fn
    print(p.read_text(errors="ignore"))


def main():
    ap = argparse.ArgumentParser(description="GbotAR0 Fleet Context & Memory Bridge")
    ap.add_argument("--refresh", action="store_true", help="Harvest & rebuild all sanitized dumps")
    ap.add_argument("--scan", action="store_true", help="Run zero-secret / zero-PII scan")
    ap.add_argument("--verify", action="store_true", help="Verify Cosmos double-ledger")
    ap.add_argument("--read", metavar="SECTION", help="Read section: mo|sops|tasks|how|what|context|index|all")
    args = ap.parse_args()
    if args.refresh:
        refresh()
    if args.scan:
        scan()
    if args.verify:
        verify_ledger()
    if args.read:
        read_section(args.read)
    if not any([args.refresh, args.scan, args.verify, args.read]):
        ap.print_help()


if __name__ == "__main__":
    main()
