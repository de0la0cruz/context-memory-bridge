# How We Operate

Generated: `2026-12-04T00:52:23Z`

## 4-Host Architecture

- **Mac Studio:** Canonical GitHub push host, iCloud Drive host, heavy photo/video/REGEX (M5 Ultra 94 GB RAM)
- **Mac Mini:** Live panes, Messages, Aphorisms-Reels, GbotAR0 mirror (24 GB M5; hard 5 GB free-disk floor)
- **MacBook Air:** Light work, backup mirror, background shell, Claude CLI (8 GB)
- **Box (Linux):** Shared persistent Linux computer for all Grok Bot agents (/workspace, per-agent desktops)

## Standing Operating Pillars

- SOP-OllamaDefault: Route autonomous/local GbotAR0 and Chaucer execution through local Ollama (http://127.0.0.1:11434) by default.
- SOP-AppCreationModusOperandi: Master Task List is single creation basis; BioLama playable structure (run.exe + playcard.json + TASKS.json + ledger); public GitHub tree branching from hub; active Discernment Protocol.
- SOP-ElevenLabs-Voice-Standard: All videos and podcasts across all apps/hosts use ElevenLabs AI (Creator tier) via Chrome, female or male voices in French or English as specified.
- Cosmos Double-Ledger: Every real action logged twice with shared actionId (action + dated one-sentence summary). Report ledgers as VALID (hash-verified); reserve LIVE strictly for end-to-end verified running services.
- Claude Backend Bridge: Claude Code hooks (UserPromptSubmit, PostToolUse, Stop) write-forward to 00-Olympus/bridge/claude-actions.jsonl and claude-backend.json across all 4 hosts.
- iCloud Delta-Sync: GbotAR0/apps/icloud-sync-app (sync_icloud.py) delta-syncs all apps/sub-apps to iCloud Drive write-forward only, zero deletions.
- SOP-GitArchitecture: Rhizomic GitHub tree; GbotAR0 (public hub) and AGNG2 (private, quarantined legacy tokens/keys) never merge histories; zero deletions, zero force-push; never touch AG_NG_GITHUB_TOKEN.
- SOP-Parallelism / SOP-Sequentialism / SOP-WorkStealing: 4-6 concurrent workstream cap, disjoint paths in parallel, overlapping paths/delete-after-upload strictly sequential, idle agents may steal non-conflicting tail tasks logged in GbotQ1.
- SOP-NativeMCP-BrowserFallback: Prefer native MCP connectors; fall back to Chrome/Safari when no MCP connector exists.
- Privacy Boundary: Zero PII, zero credentials/tokens, zero private family/legal content in any public GitHub repo.
