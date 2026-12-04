# Unified Standing SOPs

Generated: `2026-12-04T00:52:23Z`

---

## GbotAR0/SOP-AppCreationModusOperandi.md

# SOP-AppCreationModusOperandi (Effective 2026-12-03)

**Authority.** Standing modus operandi from Edgar de la Cruz, given 2026-12-03 on live voice call `voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd` (GAR-80), and refined the same morning with the Active Discernment-and-Filing Layer (Discerner Protocol). Sibling of SOP-GitArchitecture, SOP-OllamaDefault, SOP-Four-Host-Maximization, SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-NativeMCP-BrowserFallback. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, maximum rigor, no undo, zero deletions. Never force-push. Never touch `AG_NG_GITHUB_TOKEN`.

## 0. Master task list — creation-basis pointer (read-only record)

This pointer was verified read-only on 2026-12-03 (America/Detroit). The path named in the request, `~/Desktop/GbotAR0/master-task-list/`, does **not** exist on Mac Studio, Mac Mini, or MacBook Air. The canonical creation basis is the path-scoped app below. This SOP records the pointer only; it does not modify `apps/master-task-list/` or any GAR-77 / GAR-78 / GAR-79 files.

### 0.1 GbotAR0 — single source of truth for creating every app

| Host | Path |
|---|---|
| Mac Studio, Mac Mini, MacBook Air | `~/Desktop/GbotAR0/apps/master-task-list/` |
| Box (Linux / Muse computer) | `/workspace/GbotAR0/apps/master-task-list/` |
| GitHub hub (intended) | `https://github.com/de0la0cruz/GbotAR0/tree/main/apps/master-task-list` inside `https://github.com/de0la0cruz/GbotAR0.git`, branch `main` |

Canonical files inside that directory (observed 2026-12-03):

- `master-task-list.json` — machine source of truth (`schemaVersion` 1.1.0; last generated 2026-12-02 7:30 PM ET)
- `MASTER-TASK-LIST.md` — human index (numbered table, gleaning window, links to MO / SOPs)
- `tasks/NNN-<slug>.md` — one versioned, append-only file per numbered task
- `modus-operandi.md`, `sops.md`, `reapportionment.md` — standalone sections generated from the JSON
- `append-task.js` — path-scoped add/update/regen CLI (`--commit` is local only and never force-pushes)
- `app.manifest.json` — app manifest (`gitTree.scope` = `apps/master-task-list/` inside the GbotAR0 hub; `standaloneRepo` is not created and needs Edgar's approval)
- Isolated rooms: `ai-activity/`, `edgar-messages/`; Cosmos proposals only in `cosmos-ledger-proposals/`

**Honesty note (2026-12-03 ~8:31 AM ET).** The directory is present and byte-mirrored on all four hosts, but on Studio it is still untracked in `~/Desktop/GbotAR0` (Studio `main` was ahead 3 / behind 43 vs `origin/main`). This SOP does not stage or alter those files.

### 0.2 Chaucer — structural formulation to copy (read-only)

Chaucer is the structure-and-formulation model for new app trees, not a second competing source of truth for GbotAR0 app *content*.

| Host | Path |
|---|---|
| Mac Studio, Mac Mini, MacBook Air | `~/Desktop/Chaucer/` |
| Box | `/workspace/chaucer/` (lean sync: `mcp-bridge/`, `ollama-qwen-sync/`; not the full Chaucer tree) |

Observed formulation anchors on Studio (read-only, 2026-12-03):

- Tree docs: `~/Desktop/Chaucer/GIT-TREE.md`, `~/Desktop/Chaucer/INSTRUCTIONS.md`, `~/Desktop/Chaucer/SOP-CONSOLIDATED.md`
- Playable master-task-list app: `~/Desktop/Chaucer/Apps/master-task-list/` (`INSTRUCTIONS.md`, `REFERENCE.md`, `PLAY.html`, `PLAYBOOK.md`, `README.md`, `TASKS.json`, `SOP-CONSOLIDATED.md`, `execution-log.md`, `master-task-list.md`)
- The same instruction-and-reference + playable skeleton is used by adopted Chaucer apps under `~/Desktop/Chaucer/Apps/` and `~/Desktop/Chaucer/CONSOLIDATED-APPS/` (example: `answering-bell/`, `ollama-engine-room/`)
- Root ledgers (do not treat as the GbotAR0 source of truth): `~/Desktop/Chaucer/master-task-list.md`, `~/Desktop/Chaucer/agent-task-list.md`

**Honesty note.** As of 2026-12-03, `~/Desktop/Chaucer` is **not** a git working tree on Studio, Mini, or Air (no `.git` at that root). Do not initialize one as a side effect of applying this SOP.

## 1. The master task list is the single source and basis for creating every app

Every app is authorized by one or more items on the GbotAR0 master task list in §0.1. No app is invented off-list. Creating an app starts by reading the authorizing task (and its dependencies), then filing the new app as a write-forward result of that task. Chaucer supplies the *structure* to copy (§0.2, §3); the master task list supplies the *reason* and the *work item*.

## 2. Every app is instruction-and-reference based and playable, modeled on BioLama

Edgar's standing model is BioLama: an app is not a static folder of notes. It is instruction-and-reference based, and it is playable.

Each new app — and each GbotAR0 sub-app under `apps/` — must include at least this Chaucer/BioLama playable set (names may be extended, never silently dropped):

| File | Role |
|---|---|
| `INSTRUCTIONS.md` | How to run and operate the app |
| `REFERENCE.md` | Canonical references, links, and constraints |
| `PLAY.html` and/or `PLAYBOOK.md` | The playable entry |
| `README.md` | Short landing page |
| `TASKS.json` | Machine-readable task hook for the app |
| `execution-log.md` | Append-only execution history |

Local execution of any playable or autonomous behavior of GbotAR0 or Chaucer routes through **local Ollama** per `SOP-OllamaDefault.md`: endpoint `http://127.0.0.1:11434` (never the hostname `localhost` on Studio), that host's verified default model, and the GAR-71 launchers / `ollama-local.env` files. A remote or cloud model is an exception that requires Edgar's explicit instruction for that run.

## 3. Each app gets its own Git tree, copied from the Chaucer app's structure and formulation

1. Copy the Chaucer formulation in §0.2 and the BioLama file set in §2 into the new app's tree. Do not merge Chaucer's (or AGNG2's) git history into the new tree.
2. Each app gets its **own Git tree** — a separate repository when Edgar approves one, otherwise a path-scoped tree under the GbotAR0 hub (`apps/<app

... [truncated at 6000 chars; see source file]

---

## GbotAR0/SOP-ElevenLabs-Voice-Standard.md

# SOP — ElevenLabs Creator Voice Standard (All Videos & Podcasts)

**Effective:** 2026-12-03 (Edgar de la Cruz directive, group room 7:42 PM ET)  
**Scope:** All apps, sub-apps, video pipelines, and podcast pipelines across all 4 hosts (Mac Studio, Mac Mini, MacBook Air, Linux box).

## Standing Rule
- **Voice Provider:** ElevenLabs AI — Edgar's **Creator**-tier subscription.
- **Execution Route:** Generate voice audio through **Chrome** (signed-in ElevenLabs web studio) moving forward for all videos and podcasts.
- **Voice Selection:** Use **female** or **male** voices in **French** or **English**, as specified per project, video, or episode.
- **Integration:** Referenced in `00-Olympus/bridge/RHIZOME-BRIDGE.json` (`voice_standard`), `SOP-AppCreationModusOperandi.md`, `apps/master-task-list/modus-operandi.md`, `apps/master-task-list/sops.md`, and `apps/master-task-list/MASTER-TASK-LIST.md`.
- **Guardrails:** Write-forward only; zero deletions; never store or commit ElevenLabs credentials, cookies, or API keys in any Git tree.


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.

---

## GbotAR0/SOP-Four-Host-Maximization.md

# SOP-Four-Host-Maximization

Version: 1.0 · Date: 2026-12-02 (America/Detroit) · Owner: Edgar de la Cruz
Applies to: every Grok Bot agent, lane, and sub-app working inside `GbotAR0`.
Companions: `SOP-Parallelism.md`, `SOP-Sequentialism.md`,
`GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md`.

## 1. Purpose
Use all four hosts at once, connected on the backend, so no host idles and no
work is duplicated. `GbotAR0` is one logical folder that is mirrored live
across the hosts — never hand-copied.

## 2. Hosts (verified 2026-12-02)
| Host | Hardware | RAM | Free disk | Role in GbotAR0 |
| --- | --- | --- | --- | --- |
| Mac Studio | Apple M5 Ultra (30 CPU / 64 GPU) | 96 GiB | 816 GiB | CANONICAL. Heavy archiving, staging, browser platform checks. |
| Linux box | 8 vCPU, no GPU | 15 GiB | 42 GiB (`/workspace`) | CANONICAL. Scripting, SOP mirror, light text work, git. |
| Mac Mini | Apple M4 Pro (12 CPU / 16 GPU) | 24 GiB | 1.6 GiB (below 5 GB floor) | MIRROR. Live panes, RSS handling, source of offload jobs. |
| MacBook Air | Apple M1 (8 CPU / 8 GPU) | 8 GiB | 29 GiB | MIRROR. Light work and backup. |

Constraint: the Mini has almost no free disk. Never stage, buffer, or create
temp archives on the Mini. Stream off it (SSH, once approved) or work on the
Studio. Never write large files to the Mini or the Air.

## 3. Real-time mirror topology (not ad-hoc copies)
- Canonical `GbotAR0` lives on Mac Studio (`~/Desktop/GbotAR0`) and the Linux
  box (`/workspace/GbotAR0`). The two canonicals hold identical content.
- Mac Mini (`~/Desktop/GbotAR0`) and MacBook Air are mirrors. A change to either
  canonical must propagate to the mirrors in real time. A mirror is a live
  replica, not a snapshot.
- Mirrors are read-mostly. Edit canonical, never a mirror. A change made on a
  mirror is a conflict to surface, not a silent overwrite.
- Propagation is by a live sync channel (file watcher plus sync, or git
  fetch/pull on change). Until it is set up, the interim rule is: write both
  canonicals identically, verify with sha256, then update the mirrors. Label
  the gap in `GbotS1` instead of calling it "mirrored".
- Every sync is verified by sha256 on both ends. Mismatch halts the lane.
- Zero deletions. Sync never removes files on a host without owner approval.
- Git (GitHub through the existing connection) is the durable history. Pull
  before push. If the remote is ahead (the Mini has 2 remote commits), pull
  first. Rotate any leaked secret before pushing; never commit one.

## 4. Backend-connected execution
- AI runs in the cloud; shell and file operations run on the host that owns the
  data. Place each job on the host where its inputs live or where disk is free.
- Studio: archives, zips, staging, Chrome-based checks (Drive upload, podcast
  platform checks).
- Linux box: scripts, verification, hashing, SOP and doc authoring, git.
- Mini: RSS feed handling and live panes only; source of streamed offloads.
- Air: light work and backup targets within its 29 GiB.
- Mini-to-Studio streaming needs the Mini's SSH public key authorized on the
  Studio. That is a pending owner approval; do not self-authorize.
- Large data goes host-to-host (stream, no temp copy) or Studio-to-Drive. The
  Google Drive connector caps at about 750 KB per call; use it only for small
  files.

## 5. Concurrency
- Active workstream cap: 4–6 at once. The platform cannot honestly run more.
- 45 is the aspirational pool, held as queued tails by `GbotQ1 · Queue Manager`.
  Items move from the pool into the 4–6 active slots as slots free up, so no
  agent idles.
- Disjoint paths or hosts, and read-only observers, run in parallel
  (`SOP-Parallelism`). Overlapping paths, verification gates, and
  delete-after-upload dependencies run in strict write-forward order
  (`SOP-Sequentialism`). Halt on a failed verification.
- Google Drive offload budget: 70 GB total (Lane A 44 GB plus 26 GB headroom).

## 6. Per-prompt governance rule
Every prompt or significant action must:
1. Discern which part of the app it touches — which sub-app under
   `GbotAR0/apps/`, which lane, which host.
2. Update the matching artifacts, and only those that changed:
   a. the `GbotAR0` git tree (commit with a message summarizing the change; push
      to GitHub),
   b. the master task list,
   c. the SOPs (`SOP-Parallelism`, `SOP-Sequentialism`, this SOP),
   d. the modus operandi / standing-instruction archive.
3. Record the result in `GbotS1 · Status Monitor` and queue the next tail in
   `GbotQ1 · Queue Manager`.
4. Verify by sha256 on every host holding a canonical copy.

## 7. Lanes (status as of 2026-12-02)
- A · Gallery Drive upload, 44 GB, via Studio Chrome.
- B · Workbench zip to Studio, 36.17 GiB.
- C · AGNG2 quarantine with audit log.
- D · Four-host cleanup within the 70 GB Drive budget.
- E · Podcast (Weekly AI Updates) multi-platform verification.
Streaming for A–D is gated on the Mini-to-Studio SSH key approval.

## 8. Hard rules
- Zero deletions without explicit owner approval.
- No secrets in git or in chat. Inventory counts only (32 leaked tokens and 62
  private keys in old ag-ng-2 snapshots are to be rotated).
- Irreversible or externally visible actions need explicit owner approval.
- AGNG posts publish only as videos.

---

## GbotAR0/SOP-GitArchitecture.md

# SOP-GitArchitecture (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. Sibling of SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-Four-Host-Maximization. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions.

## 1. Architecture: two separate repos, one rhizomic hub

| Tree | GitHub repo (remote `origin`) | Role |
|---|---|---|
| **GbotAR0** | `https://github.com/de0la0cruz/GbotAR0.git` | Hub. Own clean history. App tree with sub-apps under `apps/`. |
| **AGNG2** | `https://github.com/de0la0cruz/agng-corpus-architect.git` (remote of Mini `~/Desktop/openai-codex-execution-prompt-ag-ng-2`) | Separate tree. Holds the old `ag-ng-2` snapshots and the quarantine. |

Rules:

1. `GbotAR0` and `AGNG2` are **separate GitHub repositories**. They never intersect directly, never merge histories, never share a working directory, and never share a `.git`.
2. Connection is **rhizomic**, with `GbotAR0` as the hub. `GbotAR0` refers to `AGNG2` only by an **external link / manifest** (`EXTERNAL-REPOS.md` in the GbotAR0 root), or, if Edgar later approves it, a clean **submodule pointer** (`.gitmodules` entry that records a URL and a commit SHA, with no history imported). No subtree merge, no `git merge --allow-unrelated-histories`, no copying of AGNG2 files into GbotAR0, no symlink from one working tree into the other.
3. The link is one-directional for references: GbotAR0 may name AGNG2; AGNG2 content is never vendored into GbotAR0.
4. Link mechanism today: **`EXTERNAL-REPOS.md` manifest** (URL, purpose, local path per host, link type = external reference). No `.gitmodules` exists yet. Adding one is a separate approved action.

## 2. Quarantine boundary (hard rule)

- The **32 leaked GitHub tokens** and **62 private keys** found in old `ag-ng-2` snapshots stay **quarantined strictly inside the AGNG2 tree**.
- They are **never pulled into, copied into, referenced by, or rotated from** the GbotAR0 tree. No GbotAR0 file, commit message, manifest, log, or SOP may contain a raw value, a fingerprint, or a path that points at one. Counts (32 / 62) are the only thing GbotAR0 documents.
- Rotation and revocation of those credentials is handled as an AGNG2-side task by Edgar, outside GbotAR0 automation. GbotAR0 agents do not touch them.
- Before any GbotAR0 commit, a secret-pattern scan of the staged paths must come back clean. A hit halts the commit.

## 3. GbotAR0 history and credentials

- GbotAR0 keeps a **clean, linear-intent history**: no force-push, no history rewrite, no imported AGNG2 commits. Commits are made by explicit path, with a summary message, under the Standing Git-Tree Update Rule (one writer on `.git` at a time).
- Access uses **new minimum-scope GitHub PATs scoped to the GbotAR0 repository only**, with the minimum permissions for **push and read** (fine-grained: Contents read/write, Metadata read). No AGNG2 scope, no org-wide or `repo`-wide classic tokens.
- PATs are stored only in the GbotAR0 credentials location on the Mini, Studio, and Linux box, outside any tracked path (git-ignored, mode 600). Reports name the token (name only) and the storage path, never the value.
- Old tokens that were scoped to GbotAR0 are revoked or left unused. Creating or revoking a token is done by Edgar's explicit approval.

## 4. Per-host notes

- Mini and Studio hold the GbotAR0 git working tree. The Linux box and MacBook Air hold byte-identical SOP copies.
- Mirrors are real-time mirrors of the canonical tree (Studio and Linux box canonical). Git writes happen on one host at a time.
- The AGNG2 working directory on the Mini is read from only with read-only commands such as `git remote -v`. Its history and contents are never altered by GbotAR0 work.

---

*End of SOP-GitArchitecture. Effective 2026-12-02. Sibling: SOP-WorkStealing.*

---

## GbotAR0/SOP-NativeMCP-BrowserFallback.md

# SOP-NativeMCP-BrowserFallback (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. Companions: SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-GitArchitecture. Operating mode: write-forward only, zero deletions.

## Rule

1. **Route work to hosts that have a native app or MCP connection first.** For each app or service, pick the host (Mac Studio, Mac Mini, MacBook Air, Linux box) that already has a native app, connector, or MCP server for it, and run the work there.
2. **Where a native MCP connection does not exist, or cannot be added for that app, Chrome or Safari on the appropriate host is the standard workaround.** Use the host where the browser is already signed in to that service. Prefer Studio Chrome for heavy browser work.
3. Order of preference: native MCP/app connection, then browser (Chrome or Safari) on the signed-in host, then ask Edgar. Do not use workarounds that bypass sign-in, copy session cookies or tokens, or drive a session by reading credentials. When a sign-in or CAPTCHA needs Edgar, stop and ask.
4. Host choice still obeys the 4–6 workstream cap, single-writer sequencing, and the work-stealing verification gate. A browser fallback task is a normal task in GbotQ1 · Queue Manager and may be stolen like any other, as long as the stealing host has the signed-in browser session.
5. Log which route was used (native MCP or browser fallback) and which host in the task's receipt.

## Ongoing multi-platform podcast posting (Weekly AI Updates)

Podcast posting is distributed across hosts according to the rule above:

- **Apple Podcasts** (Podcasts Connect), **Spotify** (Spotify for Creators), **YouTube Podcasts** (YouTube Studio), and **the podcast hosting platform** that serves the RSS feed.
- Each platform goes to the host with a native app or MCP connection. Where none exists, use Chrome or Safari on the host signed in to that platform (Studio Chrome by default; the Mini for RSS-feed checks).
- Standing podcast rule: video-only episodes.
- Verification receipts are recorded per platform in the status queue (Lane E).

---

*End of SOP-NativeMCP-BrowserFallback. Effective 2026-12-02.*

---

## GbotAR0/SOP-OllamaDefault.md

# SOP-OllamaDefault (Effective 2026-12-03)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-03 (t3823u). Sibling of SOP-GitArchitecture, SOP-Four-Host-Maximization, SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-NativeMCP-BrowserFallback. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions.

## 1. Rule

Whenever **GbotAR0** or **Chaucer** are called on or run autonomously — whether on Ollama, a local app on Edgar's computers, Mesh, Grok Bot, or Muse, prompted or unprompted — route execution through local Ollama (`http://127.0.0.1:11434`) on that host by default.

This applies equally when the call comes from this Grok Bot app, from the Muse app, from Mesh, or from any other autonomous runner, and it applies whether or not a prompt was issued.

Default means:

1. Use the host-local Ollama daemon at `http://127.0.0.1:11434`. Do not use the hostname `localhost` (see the Studio dual-daemon note in §2).
2. Use that host's verified default model from the table in §2, unless Edgar names a different installed local model for that run.
3. Do not route GbotAR0 or Chaucer inference through a remote or cloud model by default. A remote path is an exception that requires Edgar's explicit instruction for that run.
4. Launch and env wiring go through the GAR-71 launchers and `ollama-local.env` files listed in §3.

## 2. Per-host default endpoints and models (verified GAR-71, 2026-12-03)

Every host uses the same endpoint. The default model is the one verified live on that host.

| Host | Machine id (prefix) | Endpoint | Default model |
|---|---|---|---|
| Mac Studio | `46e57831` | `http://127.0.0.1:11434` | `qwen3-coder:30b` |
| Mac Mini | `ec55850d` | `http://127.0.0.1:11434` | `qwen2.5:7b-instruct` |
| MacBook Air | `9a4a92f7` | `http://127.0.0.1:11434` | `qwen2.5-coder:7b` |
| Box (Linux) | — | `http://127.0.0.1:11434` | `qwen2.5:1.5b-instruct` |

**Studio dual-daemon note.** Mac Studio has two Ollama daemons bound to port 11434. `127.0.0.1` reaches the daemon that holds the installed models (including `qwen3-coder:30b`). `localhost` may resolve to `::1` and hit the empty `Ollama.app` daemon (also listening on LAN `*:11434`). Always pin `127.0.0.1`. The GAR-71 launchers already do this.

## 3. Launchers and env (GAR-71)

Source `ollama-local.env` or run the matching launcher. Do not edit the Chaucer `mcp-bridge/` tree to change the endpoint; the Chaucer launcher sources the env and then starts the existing bridge.

**GbotAR0** (`run-ollama-local.sh` + `ollama-local.env`):

- Studio / Mini / Air: `~/Desktop/GbotAR0/apps/gbot-s1-status-monitor/ollama-qwen/`
- Box: `/workspace/GbotAR0/apps/gbot-s1-status-monitor/ollama-qwen/`

Usage: `run-ollama-local.sh --probe --smoke` or `run-ollama-local.sh --chat "…"`. The launcher sources `ollama-local.env` and pins `--model` to `GBOTAR0_OLLAMA_MODEL` unless a `--model` argument is already present.

**Chaucer** (`run-chaucer-bridge-local.sh` + `ollama-local.env`):

- Studio / Mini / Air: `~/Desktop/Chaucer/ollama-qwen-sync/`
- Box: `/workspace/chaucer/ollama-qwen-sync/`

Usage: `run-chaucer-bridge-local.sh` (stdio) or with the bridge's existing `--http` flag. The launcher sources `ollama-local.env` (sets `OLLAMA_BASE_URL=http://127.0.0.1:11434` and `CHAUCER_OLLAMA_MODEL`) and execs `../mcp-bridge/server.js`.

Each host's `ollama-local.env` is local to that host. It sets `OLLAMA_BASE_URL`, `OLLAMA_QN_BASE`, `CHAUCER_HOST_ROLE`, `GBOTAR0_OLLAMA_MODEL`, and `CHAUCER_OLLAMA_MODEL`. The `OLLAMA_API_KEY=ollama` value in those files is a placeholder, not a secret.

## 4. Operating constraints

- Write-forward only. Zero deletions. No force-push, no history rewrite, no merge of diverged git histories as part of applying this SOP.
- This SOP is a byte-identical file in the GbotAR0 SOP directory (alongside `SOP-GitArchitecture.md`) and in each Chaucer `ollama-qwen-sync/` directory.
- Host notes from GAR-71 that remain in force: MacBook Air is memory-constrained; Mac Mini free disk is below the 5 GB floor and has no room for larger models; the box is limited to the installed 0.5B / 1.5B models while the Ollama registry CDN is blocked from there. Do not pull or overwrite models as part of ordinary GbotAR0 or Chaucer launches.

---

*End of SOP-OllamaDefault. Effective 2026-12-03. Authority: t3823u. Sibling: SOP-GitArchitecture.*


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.

---

## GbotAR0/SOP-Parallelism.md

# SOP-Parallelism

**Standing Standard Operating Procedure for GbotAR0, GbotQ1 Queue Manager, GbotS1 Status Monitor, the master sequencer, and every host lane across the Mac Studio, Mac Mini, MacBook Air, and Linux box.**

| Field | Value |
| --- | --- |
| Document | SOP-Parallelism |
| Effective date | 2026-12-02 (America/Detroit) |
| Authority | Standing operating instruction for GbotAR0 and all companion lanes named above |
| Companion SOP | SOP-Sequentialism (same effective date; apply both as one decision system) |
| Conflict rule | When instructions conflict, the newest dated entry wins |
| Operating mode | Write-forward only. No-undo. Maximum possible rigor. Zero deletions without explicit post-verification approval. A written reason is required at every handoff. |

This file is authoritative operating instruction, not mere reference. If a later dated entry in a standing memory or archive file amends this SOP, that newer dated entry wins. Until then, this document governs when work may run concurrently.

---

## 1. Purpose

This SOP defines when tasks **may** run concurrently, the hard concurrency cap, and the step-by-step decision procedure for choosing Parallel versus Sequential. It exists so agents do not invent parallelism, do not overload a host, and do not start a second writer against a path, parent directory, or exclusive lock that another job already holds.

Parallelism is a privilege earned by passing every check in the Decision Procedure. It is never the default when a check is inconclusive. Inconclusive means Sequential.

---

## 2. Standing operating mode (binds every parallel job)

These rules bind whether a job is running alone or in a parallel set:

1. **Write-forward only.** Create, copy, move-into-new-destination, archive, upload, and log forward. Do not "undo," roll back, restore-over, or rewrite history to clean up a mistake. If a step is wrong, halt, leave the work in place, log the reason, and wait for an explicit next instruction.
2. **No-undo.** There is no implicit reverse of a copy, move, zip, or upload. "Put it back" is a new, separately approved write-forward action, never an automatic rewind.
3. **Maximum possible rigor.** Every start, pause, handoff, and completion must have a written reason, a verification result, and a recorded target path and host.
4. **Zero deletions without explicit post-verification approval.** Parallel jobs must not delete sources, intermediates, or "leftovers" when they finish. Deletion is never concurrent with the work that produced the candidate for deletion. It is a later, gated, sequential decision under SOP-Sequentialism, and only after verification has passed and Edgar has approved the specific deletion.
5. **Observers may watch; they may not write.** Status pages, GbotS1 Status Monitor, and other read-only lanes may run continuously alongside writers. They must not create, move, zip, upload, or delete files on any host.

---

## 3. When tasks MAY run concurrently

A set of tasks may run at the same time only when **all** of the following are true:

### 3.1 Disjoint filesystem target paths

- Each writer’s destination path, and any path it will modify, is disjoint from every other writer’s destination and modify set.
- "Disjoint" means no shared file, no shared directory, and no shared parent directory that one job will rewrite, re-pack, rename, or move.
- A read of a source tree may proceed in parallel with another job only when that source tree is not being written, moved, or deleted by the other job. If one job is still splitting, moving, or otherwise mutating a tree, a second job must not start reading that same tree for archive or upload.
- Reads of *already-verified, stable* source trees may proceed in parallel when the writers’ *targets* are disjoint (for example: three Mini source folders, already verified stable, streaming into three different Studio destination folders).

### 3.2 Separate hosts, when the work is host-local and the paths stay disjoint

- Jobs whose file operations run on different hosts (Mac Studio, Mac Mini, MacBook Air, Linux box) may run concurrently, provided they do not write the same shared volume, the same network destination (for example the same Google Drive folder being mutated by two uploaders), or the same exclusive local resource.
- AI inference runs in the cloud for all lanes. Host separation refers to where shell commands and file operations execute, not to where the model runs.
- Heavier writers (large archives, staging, uploads) should be placed on the host with adequate free disk and memory (typically the Mac Studio). Lighter or read-only work may be placed on the Air or Linux box. The Mac Mini is a constrained host and must pass the disk-floor check before any additional writer is started there.

### 3.3 Read-only observers alongside a writer

- A read-only observer (UI-status Page agent, GbotS1 Status Monitor, master sequencer coordination, logging that does not touch the job’s target paths) may run continuously while writers run.
- Observers must take **zero** write or delete locks on job paths. Status updates to a Grok Bot Library Page or a status chat are cloud-side and do not count as a filesystem write on a host.

### 3.4 Zero shared write/delete locks

- No two jobs may hold a write lock or a delete lock on the same path, the same parent tree, or the same exclusive resource (a single upload session to the same Drive destination, a single disk that is already under its floor, a single interactive browser sign-in that another job needs, or a single exclusive archive filename).
- A delete lock is always exclusive, and under this operating mode it is also postponed: no job in a parallel set may take a delete lock at all.

If any of 3.1–3.4 fails, the set is not eligible for parallelism. Apply SOP-Sequentialism.

---

## 4. Concurrency limits

| Limit | Rule |
| --- | --- |
| Real enforced cap | **4–6 concurrent active workstreams.** This is the hard practical ceiling in Gro

... [truncated at 6000 chars; see source file]

---

## GbotAR0/SOP-Sequentialism.md

# SOP-Sequentialism

**Standing Standard Operating Procedure for GbotAR0, GbotQ1 Queue Manager, GbotS1 Status Monitor, the master sequencer, and every host lane across the Mac Studio, Mac Mini, MacBook Air, and Linux box.**

| Field | Value |
| --- | --- |
| Document | SOP-Sequentialism |
| Effective date | 2026-12-02 (America/Detroit) |
| Authority | Standing operating instruction for GbotAR0 and all companion lanes named above |
| Companion SOP | SOP-Parallelism (same effective date; apply both as one decision system) |
| Conflict rule | When instructions conflict, the newest dated entry wins |
| Operating mode | Write-forward only. No-undo. Maximum possible rigor. Zero deletions without explicit post-verification approval. A written reason is required at every handoff. |

This file is authoritative operating instruction, not mere reference. If a later dated entry in a standing memory or archive file amends this SOP, that newer dated entry wins. Until then, this document governs when work must run strictly in order, how verification gates close, and when everything must halt.

---

## 1. Purpose

This SOP defines when tasks **must** run strictly in order, the write-forward gating protocol, and the step-by-step decision procedure for choosing Sequential versus Parallel. It exists so no second writer starts on a path that is still changing, so no upload or archive begins before its upstream split is verified, and so no deletion is even proposed until the copy, archive, or upload that would justify it has been verified and explicitly approved.

Sequentialism is the default whenever a Parallel check in SOP-Parallelism fails or is inconclusive.

---

## 2. Standing operating mode (binds every sequential job)

These rules bind at every gate, not only at the start of a sequence:

1. **Write-forward only.** Advance by creating new destinations, verified copies, archives, uploads, and written logs. Do not unwind a prior step, restore-over a destination, or "put it back" as an implicit rollback. A corrective action, if required, is a new write-forward step with its own approval and verification.
2. **No-undo.** There is no automatic reverse of a move, split, zip, or upload. Halt leaves the tree as it stands.
3. **Maximum possible rigor.** Byte counts, checksums (when used), exit state, path lists, and a written handoff reason are part of the work, not optional commentary after the work.
4. **Zero deletions without explicit post-verification approval.** A deletion is never "the last step of the same job." It is a later, separately gated action. The sequencer must not infer approval from "once it's uploaded you can delete it." Approval must name the specific paths and must come after verification has already passed.
5. **One exclusive writer at a time on a contended path or lock.** Other work may continue only if SOP-Parallelism’s Decision Procedure independently allows it on disjoint paths and resources.

---

## 3. When tasks MUST run strictly in order

A set of tasks must run one after another, with a closed verification gate between them, when **any** of the following is true:

### 3.1 Writes, moves, or deletes on the same path or parent directory

- Two jobs would write, move, rename, split, or delete the same file, the same directory, or a parent directory that either job will mutate.
- A downstream job needs to read a tree that an upstream job is still splitting, moving, or verifying.
- Example shape: a publishing split that reorganizes a tree must finish and verify before any archive or upload reads that tree or its extras folder.

### 3.2 Verification gates between steps

- The downstream job is defined to start only after the upstream job has completed **and** passed verification (byte counts, checksums where applicable, exit state, manifest completeness).
- "The first job has started" or "the first job looks done" is not a closed gate. Only a recorded passing verification closes it.
- The master sequencer pauses at the gate, verifies, logs the reason for the handoff, and only then releases the next job.

### 3.3 Delete-after-upload (or delete-after-archive) dependencies

- Any plan that would remove Mini (or other host) originals after a copy, zip, staging, or Drive upload is strictly sequential:
  1. Produce the archive or upload.
  2. Verify it (bytes, checksums / manifest, destination presence, exit state).
  3. Log the verification and wait.
  4. Obtain explicit approval naming the paths to delete.
  5. Only then, as a separate job, perform the deletion.
- Steps 1–4 must never overlap with step 5. Steps 1–2 must never overlap with a second writer on the same source or destination.

### 3.4 Shared exclusive resource locks

- Two jobs need the same exclusive lock: the same write target, the same archive filename, the same Google Drive destination being mutated, the same interactive sign-in session, or the same host volume that cannot accept a second writer under the disk floor.
- Exclusive locks are released only after the holding job completes **and** verifies, or after a documented halt that leaves the lock clearly recorded so no successor starts in ignorance of the failure.

If none of 3.1–3.4 apply and SOP-Parallelism’s five checks all pass, the jobs may run concurrently under SOP-Parallelism.

---

## 4. Write-forward gating protocol

This protocol is mandatory at every handoff in a required sequence. It is also mandatory before any queued tail item from GbotQ1 is allowed to start on a path that had an upstream gate.

### Gate 0 — Pre-start hold

- Do not start job N+1 while job N is running, unverified, or failed, if this SOP requires order.
- Confirm the target host, the exact paths, the disk floor, and that the job will not delete anything.
- Log why the sequence is this order (one written reason).

### Gate 1 — Run only the current job to completion

- A single exclusive writer holds the contended path or lock.
- Observers (status Page, GbotS1, sequencer coordination) may wat

... [truncated at 6000 chars; see source file]

---

## GbotAR0/SOP-WorkStealing.md

# SOP-WorkStealing (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. It companions SOP-Parallelism and SOP-Sequentialism. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions, maximum rigor.

### Rule

When an agent has a long task tail and another agent is idle or free, agents are permitted to **steal work from each other** so that all agents stay continuously busy with no idle time. Stealing never overrides the **4–6 active workstream cap** (45 remains the aspirational pool only) and never overrides **single-writer sequencing for file-moving jobs**. GbotQ1 · Queue Manager never invents a job to keep an agent busy. It only moves a task that already exists in a tail.

### Verification gate (before taking a stolen task)

The stealing agent must verify that the stolen task's **target path does not conflict with its own current work**. That means:

1. List the stealing agent's current target paths (reads and writes) and host.
2. List the stolen task's target paths and host.
3. Refuse the steal if the stolen task writes to a path the stealing agent is reading or writing, if any path is an ancestor or descendant of another, or if it would put a second writer on any path. That includes `~/Desktop/GbotAR0/.git`, which has one writer at a time under the Standing Git-Tree Update Rule.
4. Refuse the steal if the task sits behind an unpassed verification gate (SOP-Sequentialism), or if it is a delete-after-upload step whose upload has not been verified.
5. Refuse the steal if it would make the active count exceed the cap, or if it needs a host condition that is not met (for example a new large writer on the Mac Mini while free disk is at or below the 5 GB floor).
6. Read-only tasks may be stolen freely if they pass steps 3 and 5. A task is stolen only if it is unstarted. Never take a task from the middle of a run.

If any check fails, the steal does not happen. Leave the task where it is, record the refusal and its reason, and try the next tail item.

### Logging gate (every steal)

Every steal must be logged in **GbotQ1 · Queue Manager** before the stolen task starts. Each entry carries:

- task name
- source agent
- destination agent
- date and time in America/Detroit
- target paths and host
- the result of the verification gate, and the active workstream count against the 4–6 cap

A steal with no log entry is void. Stop the task, log it, and then restart under the SOP. Deliver a copy of each entry to GbotS1 Status Monitor, not to the main chat. Refused steals are logged the same way, with the reason.

### Interaction with the other SOPs

- **SOP-Parallelism:** a stolen task is a new job joining a parallel set, so Steps A–E are run again with the stealing agent's current work included.
- **SOP-Sequentialism:** a stolen task keeps its place in the order. Stealing moves who does the task, never the order or its gates. File-moving jobs keep one writer per target path.
- **Standing Git-Tree Update Rule:** each steal that changes files under `~/Desktop/GbotAR0` is a significant action and is committed and pushed by explicit path, with no force.
- **Halt rule:** if a stolen task fails verification, halt it, do not start its dependents, delete nothing, log it in GbotQ1 and GbotS1, and wait for instruction.

---

*End of SOP-WorkStealing. Effective 2026-12-02. Companions: SOP-Parallelism, SOP-Sequentialism.*

---

## GbotAR0/apps/master-task-list/sops.md

# SOPs

Standing procedures referenced by the master task list (updated 2026-12-03 7:41 PM ET). Files marked "repo root" live at the root of `de0la0cruz/GbotAR0`; this app summarizes and links them and does not copy them.

1. **SOP-Parallelism** — `SOP-Parallelism.md (repo root)`
   When work may run concurrently: disjoint target paths, different hosts, read-only vs write-safe. Real cap 4-6 active workstreams.
2. **SOP-Sequentialism** — `SOP-Sequentialism.md (repo root)`
   When work must run in order: same path written, verification gate between steps, delete-after-upload dependency. Gate every handoff.
3. **SOP-WorkStealing** — `SOP-WorkStealing.md (repo root)`
   Idle agents may steal tail tasks after verifying target-path disjointness; never exceeds the 4-6 cap.
4. **SOP-Four-Host-Maximization** — `SOP-Four-Host-Maximization.md (repo root)`
   Use Studio, Mini, Air and box together as one mirrored GbotAR0 folder; canonical = Studio + box; mirrors read-mostly.
5. **SOP-GitArchitecture** — `SOP-GitArchitecture.md (repo root)`
   GbotAR0 and AGNG2 are separate repos; clean linear history, no force-push; secret scan before every commit; GbotAR0-only minimum-scope PATs; halt git writes if Mini has under 1 GiB free.
6. **SOP-NativeMCP-BrowserFallback** — `SOP-NativeMCP-BrowserFallback.md (repo root)`
   Native MCP/app first, signed-in Chrome/Safari fallback second, ask Edgar third; log the route used in the task receipt.
7. **70 GB Google Drive offload budget** — `GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md §0`
   All Drive landings fit 70 GB; confirm headroom after each large upload; no source deletion until Drive verification.
8. **5 GB Mac Mini free-disk floor** — `SOP-GitArchitecture.md + archive §0`
   Keep at least 5 GB free on the Mini; halt git writes under 1 GiB; tiny text/JSON only on the Mini until cleaned.
9. **8-platform sequential social posting and rundown** — `apps/social-posting/README.md`
   Post across platforms sequentially with a receipt per platform; AGNG posts publish only as videos; posting needs explicit approval.
10. **Voice-call live transcript and recap** — `apps/voice-live-transcript/README.md`
   Stream user and assistant deltas live; saved call files ingest at call end; recap posted to chat after the call ends.
11. **ElevenLabs Chrome narration v1** — `SOP-ElevenLabs-Voice-Standard.md (repo root)`
   WRITE_FORWARD v1 details in docs/NARRATION_POLICY.v1.md; required voice/model/language/script/audio hash, consent/disclosure and quota metadata; no API, silent fallback or rerender of approved assets.

_Part of the [Master Task List](MASTER-TASK-LIST.md)._

## ElevenLabs Creator Voice Standard (2026-12-03)
- **Provider & Tier:** ElevenLabs AI (**Creator** subscription), operated through **Chrome**.
- **Voices:** Female or male voices in **French** or **English**, as specified per video or podcast episode.
- **Scope:** Applies to all videos and podcasts moving forward across all `GbotAR0` apps, sub-apps, standalone bot repos, and all 4 hosts (Studio, Mini, Air, box).
- **Canonical SOP:** `SOP-ElevenLabs-Voice-Standard.md` and `00-Olympus/sops/SOP-ElevenLabs-Voice-Standard.md`.

---

## bot-repos/antigod-notgod-rhizombics-podcast/SOP.md

# SOP — AntiGod NotGod Rhizombics (`antigod-notgod-rhizombics-podcast`)

Show: **AntiGod NotGod Rhizombics** · 100 episodes · sequential order **100 → 001** on every platform.
Authorized by owner messages t157u, t158u, t159u, t160u, t161u. Zero PII, zero emails, zero secrets in this repo.

## STANDING RULE — Real-Time Tri-Platform Direct Podcast Publishing
**Spotify + YouTube + Apple Podcasts, each an independent direct per-episode upload.**
- Whenever an episode goes up on Spotify and YouTube, it is uploaded **directly to Apple Podcasts in real time** through Apple's
  independent channel/show: Apple Podcasts Connect → **New Show → "Add a show without an RSS feed"** → Episodes → **Add (+)** → upload audio → Save → Publish.
- **Sequential order** (100 → 001) on Apple, same as Spotify and YouTube. No random-order complication.
- **No dependence on the Spotify RSS feed.** Apple is never fed by any RSS feed, so an RSS lapse can never break Apple's sync, and nobody has to
  re-check feed sync across our many podcasts.
- The legacy RSS-based Apple draft is left untouched (zero deletions) and is **not published**.
- Real-time means per episode: when episode N is confirmed live on Spotify (and YouTube when its daily cap allows), episode N goes to Apple
  in the same working window. YouTube's 24-hour cap never blocks Spotify or Apple; YouTube catches up via its routine. Never skip an order step.

## Tooling policy (Owner t163u)
Use **local Ollama, Grok TUI and Cursor as much as possible** for planning, scripting, media remakes and checks. Cloud or paid services only with Edgar's explicit approval.

## Media and voice work items
- **Missing MP4s:** 41 episodes have no `video.mp4` on the box: **075–056** and **046–026**. First locate them (Mini `~/tmp/rhizome100` unzip; iCloud zip `AGNG-Rhizome-100-Videos-17-Folders.zip`); if not recoverable, **remake** them locally (narration + visuals), then stage and re-run the planner.
- **Voice upgrade (task RP-09):** find a multilingual AI voice, **including French**, at **<= $10/month**. Evaluate local/free first (edge-tts voices already in use, open-source local TTS), produce short samples, report cost and quality; Edgar approves any subscription before it is bought. Decide revoice of 075–001 (RP-08) with this.

## Gates (ask Edgar before crossing; never bypass)
1. Apple direct upload needs the **Apple Podcasters Program** (paid enrollment) and a sign-in only Edgar can complete (his 1:1 chat). Any purchase needs his explicit approval.
2. Apple takes **audio** files: extract an m4a/mp3 locally from each `video.mp4` (media is never committed).
3. Apple review/Publish clicks and any YouTube "Verify" click: never click Verify; Publish only inside the approved flow.
4. Rate caps (YouTube 24-hour) wait for the next window; never bypass a cap.

## Per-episode procedure (what `scripts/podcast_tri_publish_ollama.py` plans)
1. Pack present: `NNN/{video.mp4,title.txt,description.txt,caption.txt}`; audio extracted locally.
2. Spotify: upload in series order; confirm public on the show page.
3. YouTube Podcast (`@Daidalos_Zeus`, playlist in `CHANNELS_AND_LINKS.md`): daily routine at 4:00 PM ET uploads the next missing episodes.
4. Apple Podcasts direct upload of the same episode (title, description, audio), Save, Publish.
5. Read back each platform; record with `--mark <ep> <platform> <status>`; update `EPISODES_100_001.md` and `MASTER_TASK_LIST.md`; append one ledger block.

## Ollama-runnable
- `python3 app.py plan [--episode N] [--count K]` or `python3 scripts/podcast_tri_publish_ollama.py` → plan/validate against local Ollama
  (`http://127.0.0.1:11434`, auto-detected model, zero external keys). Plan only: it never uploads, signs in or reads secrets.
- `./run.exe podcast-plan` → shared GbotAR0 launcher plans the same task through Ollama and appends `execution-log.md` (git-ignored).
- Receipts: `private/receipts/tri_publish_receipts.jsonl` (git-ignored).

## App, sync and ledger
- Verify before and after: `python3 ledger/chain_cli.py verify` (VALID), `python3 app.py scan` (CLEAN), `python3 app.py check` (SHA256SUMS OK).
- One dated sentence per real action in `ledger/cosmos_chain.jsonl` (`antigod-notgod-rhizombics-podcast-ledger-1`). No force-push, zero deletions.
- Hub pointer: `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`. Bridge pointers only (`RHIZOME_BRIDGE.json`); no history merged.
- This app is separate from `latest-in-ai` (frontier AI research only); podcast work never goes there.

## Standing Voice Rule — ElevenLabs Creator (Locked 2026-12-03)
- **Standard voice engine (all videos & podcasts moving forward):** Use **ElevenLabs AI** (owner's **Creator** subscription) via Chrome on the box.
- **Voice selection:** Use female or male ElevenLabs voices in **French or English** as specified per project/episode.
- **Auth boundary:** Any ElevenLabs Chrome sign-in happens only in a 1:1 owner chat, never in a group room; zero credentials or emails stored in public repos.


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts an

... [truncated at 6000 chars; see source file]

---

## bot-repos/email-calendar-ops/SOP.md

# SOP — Email & Calendar Operations (Effective 2026-12-03)

**Authority.** Consolidated operating procedure for Edgar de la Cruz. Merges Chaucer's meeting / Zoom-link doctrine (`SOP-CONSOLIDATED` / Interview Calendar & Reminder SOP) with the **updated rules in this app**. Where an older Chaucer or GbotAR0 entry conflicts, this newer dated entry wins. Operating mode: write-forward only, maximum rigor, no undo, zero deletions. Never force-push.

Timezone for every clock in this SOP: **America/Detroit** (Eastern Time).

## 0. What this SOP governs

1. Job-inquiry and scheduling mail (Gmail, iCloud Mail, LinkedIn, job portals).
2. Physical mail arrivals in the Huntington Bank category via USPS Informed Delivery.
3. Apple Calendar bookings on a 3–4 week horizon.
4. Apple Reminders attached to those bookings.
5. Zoom-link chase and auto-cancel for video meetings.

Live credentials never enter git. This public tree holds rules, schemas, and synthetic fixtures.

## 1. Four-day mail triage (NEW standing rule)

Check the **last 4 days** of **Gmail and iCloud Mail**.

- Respond to **all unanswered job inquiries and scheduling emails**.
- Include **LinkedIn InMail** and **job-portal** threads. If the mailbox only holds a non-repliable notification, open the portal and reply there.
- An interview or screen is not "handled" until the reply is sent (or Edgar explicitly parks it) **and** the thread is marked on the board.
- Do not paste private bodies, phone numbers, or employer identities into this repository. Log a non-secret summary plus a content hash or local pointer.

## 2. USPS Informed Delivery — Huntington Bank category (NEW standing rule)

- Watch USPS Informed Delivery for pieces in the **Huntington Bank** category (statements and other financial-institution mail).
- Track **expected vs arrived**. Mark arrived only when the physical piece is in hand.
- Never commit Informed Delivery images, account numbers, or street addresses.

## 3. Apple Calendar — no overlaps (OVERRIDES Chaucer)

Chaucer's 2026-11-30 "double-book until we have a Zoom link" rule is **rescinded** for this app.

- **No overlapping meetings** on Apple Calendar. A link-pending video hold does **not** share a slot.
- Hard blocks are never double-booked. Standing hard block: **Tue/Thu 6–7 PM ET**.
- Interviews sit at least **15 minutes** apart.
- Default length is **60 minutes** unless the other party set a different length.
- Availability for employer-offered slots: weekdays **9 AM–5 PM ET**; **Wednesdays from 11 AM**; Edgar may work until 9 PM ET for owner-initiated work, but do not offer employer slots past 5 PM without his word.
- Schedule across the **next 3–4 weeks**. Do not leave the horizon empty when unanswered scheduling mail exists.
- Default interview calendar: iCloud (never a local-only or Google-only event as the system of record).

## 4. Send Edgar the calendar / meeting link (NEW standing rule)

For **every meeting created**, send Edgar the **calendar link and/or meeting link** in the operator channel. Do not report "booked" without the link itself.

When a Zoom (or other video) link later arrives on any channel, it goes into the calendar event's location/notes **immediately**, and Edgar is alerted **with the link itself**, never just "a link arrived."

## 5. Apple Reminder at T−5 minutes (OVERRIDES Chaucer)

Chaucer's "one iPhone reminder one hour before" rule is **rescinded** for this app.

- Create **one Apple Reminder per live meeting**, due **5 minutes before** start, high priority, titled with the meeting and time.
- Past meetings (historical record) get the calendar event only — no reminder for a time already gone.
- A meeting is not booked until the calendar event **and** the T−5 reminder exist, both read back.

## 6. Zoom-Link Chaser — T−60 auto-cancel (OVERRIDES Chaucer)

Chaucer's ladders used a 30-minute delete (later a T−5 delete) and allowed double-booking while a link was pending. **This app:**

1. Chase Zoom links **continuously** from booking (reach out 72–48 hours out and keep chasing).
2. If a **video** meeting still lacks a Zoom link **1 hour before start**, **delete the meeting and notify Edgar**.
3. If a link is present at T−60, **proceed**.
4. **Exempt:** phone interviews where **the employer calls you**. Those are GREEN by arrangement — never deleted for a missing link.
5. Before deleting, verify the employer's own thread (email / portal / text) for a link or phone arrangement that never reached the calendar. If one is found, update the event instead and mark it GREEN.

Color clock used by the dashboard:

| Code | When |
|---|---|
| GREEN | Link on file, or phone-employer-calls |
| CHASE | Video, no link, more than 60 minutes out |
| CANCEL | Video, no link, ≤ 60 minutes to start → delete + notify |
| CANCELLED | Already deleted under this rule |

## 7. Bookkeeping (double-ledger)

Each reply, booking, reminder, cancel, or mail arrival is logged the moment it lands:

- `execution-log.md` (this tree, append-only)
- `master-task-list/` via `append-task.js --update` (history appends; nothing is deleted)

No booking counts as done until both ledgers exist. Use `[BLOCK:…]` tags from `GIT-TREE.md` when a path cannot be written.

## 8. Public-repo hygiene

- Secret-pattern scan before every commit (`./scripts/secret-scan.sh`).
- `node master-task-list/append-task.js --check` must pass when the ledger changed.
- GbotAR0 / AGNG2 credentials are never used here. No `AG_NG_GITHUB_TOKEN`. No force-push.

## 9. Local model default

Autonomous classification or drafting on a host that runs GbotAR0/Chaucer-style local inference uses `http://127.0.0.1:11434` per `SOP-OllamaDefault.md`. `./run.exe` plays and `scripts/discern-update.js` use the same daemon and the host Qwen default. A cloud model is an exception that requires Edgar's explicit instruction for that run.

## 10. `run.exe` on every app and nested sub-app (NEW standing rule, 2026-12-03)

Every new app and nested sub-app created moving forward **

... [truncated at 6000 chars; see source file]

---

## bot-repos/latest-in-ai/SOP.md

# SOP — Latest in AI (`GbotL1`)

Standard Operating Procedures. Doctrine: [`MODUS_OPERANDI.md`](MODUS_OPERANDI.md). Times are America/Detroit (ET).
Every real action ends with a ledger append (§D.3) and `verify` = `VALID`.

---
## A. Frontier AI hunts (primary sources only)

**Cadence**
| Routine | When | Mode |
|---|---|---|
| Frontier AI Wednesday look | Wed 4:52 AM ET | full scan (`bin/hunt daily`, ~72h window) |
| Latest in AI app Tuesday search | Tue 4:00 PM ET | app search; edits the Latest in AI Page; rebuilds offline app + zip on the box |
| Weekly deep synthesis | Monday | `bin/hunt weekly` (7-day synthesis) |
| Morning micro-scan | parked | re-enable only if Edgar asks |

**Steps**
1. Pull every source in [`SOURCES.md`](SOURCES.md) §A–§E (OpenAI/Codex, xAI/Grok, Mistral/Vibe, Cursor; Claude omitted from hunts; see §E for its ancillary-tool role).
2. Keep only items with a first-party link; drop rumours, reposts and recaps.
3. Critic pass: classify each item (LAB, HARNESS, SEAM, UPGRADE, HOST, SUBSTITUTE, HOLD), two-line summary, significance 1–5.
4. Gate: hunt ≠ act; no invented GREEN/LIVE; HOLDs intact; Claude dropped.
5. Write the look card (`state/LOOK_CARD.md` in the private pack) and deliver it to Edgar casually.
6. If Edgar approves an apply: build the per-host packet (versions, install commands, fallback pins,
   "never `codex update`") and route it to `GbotAR0`; require a separate receipt per host.
7. If fetches fail: use the manual search checklist, then Chrome on the box.

---
## B. Rhizombics 100-episode podcast publishing

Show: **AntiGod NotGod Rhizombics** · episodes 100 → 001 · links in `podcasts/rhizombics/CHANNELS_AND_LINKS.md`.

1. **Stage** each episode under `NNN/{video.mp4,title.txt,description.txt,caption.txt}` (media is never committed).
   Voice: 100–076 revoiced (edge-tts Ava); 075–001 original narration unless Edgar asks for a revoice.
2. **Spotify for Creators**: upload in series order 100 → 001; confirm each episode is public on
   the show page. The RSS feed `https://anchor.fm/s/11aec97ec/podcast/rss` updates automatically.
3. **YouTube Podcast** (`@Daidalos_Zeus`, playlist `PLPowP6Rd0NRY`):
   - Upload in series order until "Daily upload limit reached".
   - Routine **YouTube AntiGod NotGod Rhizombics daily upload** runs every day at **4:00 PM ET**
     (up to 30 min late), uploads the next missing episodes, reports progress, asks for a fresh sign-in
     if YouTube needs one, and removes itself once all 100 are public. Never click "Verify" on YouTube.
4. **Apple Podcasts**: Podcasts Connect draft from RSS → Content Rights → wait for processing →
   **Publish**. Order on Apple only = random (100 first, then the other 99 shuffled, all present).
   Requires an Apple-only shuffled RSS feed (same audio) — build it only after Edgar confirms.
5. Update `podcasts/rhizombics/EPISODES_100_001.md` and the master task list after every batch.
6. Rate-limited platforms wait for the next window; never bypass a cap.

---
## C. Social media rollout & posted / not-posted manifest

1. Hold stays until the podcast rollout finishes; then post to **all** lanes:
   X `@pornotheologist`, Facebook AntiGod NotGod, IG `@pure_atheologist`, IG `@edgar.dela.cruz`,
   Threads `@pure_atheologist`, Bluesky `@edgarinthemoment`, YouTube `@Daidalos_Zeus` (Truth Social disabled).
2. Queue order after the podcast: (1) IG `@edgar.dela.cruz` once Edgar clears the device approval in his
   1:1 chat, (2) the held Bieber video to Threads `@pure_atheologist`, (3) Rhizome 075–001 across all lanes,
   (4) the new series.
3. Per-video order: X → Facebook → IG pure → IG edgar → Bluesky → YouTube → Threads.
4. Connector first (Buffer, native APIs); if disconnected or blocked → **Chrome manual fallback** on the box.
5. After each post, record `episode, platform, handle, url, ET time, status (posted | not posted | blocked: reason)`
   in the posted/not-posted manifest (`MASTER_TASK_LIST.md` §C) — never mark posted without a URL.
6. Respect daily limits (Bluesky video cap, YouTube cap, Buffer 10-slot plan).

---
## D. App, 4-host mirror sync & Cosmos ledger

1. **Edit** on the box clone `/workspace/bot-repos/latest-in-ai` (single git writer).
2. **Scan** before commit: no emails, phone numbers, tokens or keys (`app.py scan`); `private/` stays ignored.
3. **Ledger**: `python3 ledger/chain_cli.py verify` (must be `VALID`) → `append --actor agent
   --source-type action --sentence "…"` → `verify` again.
4. **Integrity**: regenerate `SHA256SUMS` (`app.py sums`) and check (`app.py check`).
5. **Commit & push** to `origin/main`. If HTTPS lacks credentials, push the same files through the
   GitHub connector, then sync the local clone with `git fetch origin && git merge --ff-only origin/main`
   (or a mixed reset to `origin/main` when the tree content is identical). No force-push, no visibility change.
6. **Hub pointer**: update `GbotAR0/apps/latest-in-ai/` (README, playcard, manifests) to the new SHA; commit only those files.
7. **Mirror**: on Studio, Mini and Air run `git -C ~/Desktop/bot-repos/latest-in-ai fetch origin &&
   git -C … merge --ff-only origin/main`, then `python3 ledger/chain_cli.py verify` and
   `python3 app.py check`. Report SHA, ledger height and status per host; unreachable = *pending*.
8. Append a `mirror_sync` block describing the measured result.

---
## E. Claude / Claude Code — minimal-use ancillary tool (reinstated Dec 3, 2026)

**Policy (Edgar, Dec 3, 2026):** Claude is back on as a *minimal-use ancillary tool*: free plan, extraneous tasks only
(side jobs that don't need Grok/Codex/Cursor), CLI backend through Claude Code, working with Ollama, on Studio, Mini,
Air and the box; the Claude web app is also present on Studio. It is **not** a hunt source (Claude/Anthropic stay
omitted from frontier hunts) and never replaces the Ollama-default rule in `SOP-OllamaDefault.md`.

**Measured install state (Dec 3, 2026, ~4:30 PM ET)** — nothing was installed or changed; all four hosts alr

... [truncated at 6000 chars; see source file]

---

## bot-repos/pornotheologist/SOP.md

# SOP — Pornotheologist

Standard Operating Procedures. Each SOP ends with a ledger block (`ledger/cosmos_ledger.py append`).

## SOP-01 Public X reads
1. Read `@pornotheologist` profile, recent posts, mentions and replies with the connected read tools.
2. Pull current trends relevant to active topics.
3. Record only what was actually returned; mark unavailable fields `unavailable`. No invented metrics.

## SOP-02 Long-form: standalone, then overflow thread
1. Draft the full text as one standalone post.
2. If it exceeds the cap, keep the strongest complete thought in post 1 and overflow the rest into a numbered thread.
3. Produce an `https://x.com/intent/post` link or a staged draft. **Never post directly.**

## SOP-03 Podcast / video staging
1. Script (language as requested, e.g. French) → narration MP3 → video (e.g. animated sketch still) at script length.
2. Captions per platform (X, Facebook, Instagram ×2, Bluesky, Threads, YouTube) + podcast metadata (YouTube Podcasts, Spotify, Apple).
3. Media files stay outside git (see `.gitignore`); the repo tracks only public-safe metadata.
4. Hand the finished files to the owner in the 1:1 chat for review and explicit publish OK, per platform.

## SOP-04 Daily analytics snapshot comparison
1. Read today's visible numbers (posts, impressions/views, engagements, followers) per platform.
2. Compare with the previous saved snapshot: absolute and percentage deltas.
3. Summarize visible audience profile and top-performing themes; recommend themes to lean into.
4. Snapshots with account data stay private (outside git). Public repo holds only the method.

## SOP-05 Secret / PII scan gate
Run `python3 runner/run.py scan` before every commit. Must return `CLEAN` with 0 findings
(no emails, phone numbers, tokens, keys, private keys). A finding blocks the commit.

## SOP-06 4-host parity
Canonical edit on Studio/box → commit locally → mirror to Mini and Air → `sha256sum -c SHA256SUMS` on each.
Report each host as `PARITY` or `pending`. Never `codex update`; no force-push.

## SOP-07 Double-ledger logging
Each real action = one block in `ledger/cosmos_chain.jsonl` (`pornotheologist-ledger-1`) with a dated
one-sentence summary, files touched, source host/origin, base approval host and `bridge_refs` to GbotAR0,
Chaucer and AGNG2 (public pointers only). The hub pointer `GbotAR0/apps/pornotheologist/` mirrors the
tip (second ledger side). Verify with `python3 ledger/cosmos_ledger.py verify` → `VALID` before and after.

## SOP-08 Discernment
After every message/activity/response run `python3 discern.py "<text>"`; apply the listed write-forward
updates (max 8 files per input; ask the owner if more).

## SOP-09 Voice generation (ElevenLabs Creator via Chrome) — standing rule, 2026-12-03
Applies to every video, podcast and audio deliverable from now on.
1. **Engine:** all voices (female and/or male, French or English as specified per item) are generated with the
   owner's **ElevenLabs AI "Creator" tier** subscription, operated **through Chrome**. Other TTS engines are
   no longer the default; use one only if the owner explicitly asks.
2. **Per item:** record the script, language, voice roles (e.g. female/male) and chosen ElevenLabs voice names in
   the staging notes (public-safe metadata only); generate each line/segment in ElevenLabs, export, and assemble
   the MP3 and the video soundtrack at the required length.
3. **Sign-in:** the owner's ElevenLabs/Chrome sign-in happens only in the owner's own 1:1 chat, never in a group
   room. No credentials, account emails, API keys or cookies are stored in this repo.
4. **Credits:** the Creator plan has a monthly character quota; check remaining credits before long dialogues and
   tell the owner if a script would exceed them. Do not invent quota numbers.
5. **Disclosure:** keep the synthetic-voice disclosure on platforms that ask for it (e.g. YouTube).
6. **Gate unchanged:** the owner reviews the MP3/video first; publishing still needs explicit OK per platform.
7. Media files stay outside git (`.gitignore`); log the action as a block (SOP-07).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.

---

## bot-repos/regex-bot/SOP.md

# SOP — REGEX & SApp0 Pipeline

1. **Lens first:** Summon GbotAR0 measure/context before any external act.
2. **Write-forward:** Never overwrite prior essays, manifests, or handoffs; append `.vN` + `.sha256`.
3. **Registry rule:** Always build against the newest completed, checksum-verified registry & Exchange (`registry.v11.yaml` / `REGULAR_EXCHANGE.v5.json`).
4. **Parallel podcast lane:** Run podcast packaging/publishing in parallel without interrupting active video generation or posting.
5. **Tracking:** Every publication attempt logs either a verified public permalink or an explicit blocker reason in `PUBLICATION_MANIFEST` and updates `POSTING_DASHBOARD.html`.
6. **Double-ledger:** Append every real action to `ledger/cosmos_chain.jsonl` with source, host, dated one-sentence summary, and SHA-256 chain link; sync across Studio, Box, Mini, and Air.

7. **ElevenLabs Voice SOP (2026-12-03):** All new video and podcast narration uses female/male voices in French or English as specified via **ElevenLabs AI** (owner's Creator-level subscription) driven through Chrome, replacing prior ChatGPT app UK voices for all new audio moving forward. Run voice generation in parallel via spawned worker without interrupting active video assembly.

---

## bot-repos/voice-memo-bot/SOP.md

# Voice Memo Bot — standing SOP (all rules to date)

Compiled 2026-12-03 from AGNG Posting `docs/SOP_CURRENT.md` (rules t3072u, t3116u, t3139u, t3475u–t3489u, t3550u, t3560u–t3578u), `docs/SCHEDULE_RULES.md`, `PARALLEL_FEED_FROM_109.md`, `PHOTO_POOL.md`, and Edgar's GAR-72 call. Reference copies are in `docs/engine-sop/`.

## 0. Modes
- **Write-forward only.** Never delete, overwrite or rewrite history. New facts are appended (new ledger rows, new commits). No force-push.
- **Maximum rigor.** Never claim POSTED, GREEN or LIVE without a verified permalink and an observed playback check. Every mirror is SHA-256 verified.
- Never touch `AG_NG_GITHUB_TOKEN`. Never type passwords, never extract cookies/session tokens, never write to iCloud from a posting lane.

## 1. Queue
- Strict catalog order (`data/ARCHIVE_CATALOG.csv` positions). No random picks.
- **Resume from the last posted memo only**: the next memo is the first catalog position after the last in-order posted memo (seed: 158 → **159**).
- **Never re-post** a memo on a platform that already has it (`data/posted-memos.json`, plus every engine ledger). `scripts/preflight.py` refuses it.
- Owner holds stay held until Edgar decides: **91** (caption/transcript problem), **99** (1.15 s silence), **119** (already live on 5 platforms), **16** owner-skipped (near-silent; live on Facebook only). Pre-post ID-scan holds are added automatically (SSN/ITIN/card patterns; the number is never logged).
- Unposted gaps below the frontier (**141**, **155**) need Edgar's call before they are posted out of order.

## 2. Platforms (8, in this order) and hosts
1. X @pornotheologist — Mini
2. Facebook page AntiGod NotGod (page only) — Studio/Mini
3. Instagram @pure_atheologist — **Studio**
4. Instagram @edgar.dela.cruz — **Mini**
5. Threads @pure_atheologist — Mini
6. Bluesky edgarinthemoment.bsky.social — Studio (API)
7. Truth Social @daidalos — Studio/Mini
8. YouTube @Daidalos_Zeus — Studio
Instagram runs in parallel: **Mini = @edgar.dela.cruz, Studio = @pure_atheologist**. One Chrome posting session per browser profile at a time.

## 3. Captions
- Verbatim, word-for-word transcript in Edgar's voice; never a summary; no hashtags added.
- **Instagram** and **Truth Social**: cut at a word boundary ending with "et cetera" when over the limit (IG 2,200). Truth Social: part 1 only, **no reply threads**.
- **Threads** and **Bluesky**: threaded with the minimal number of parts, full verbatim transcript (Threads ≤500 chars/part, Bluesky ≤300 chars/part numbered i/n, video on the first post).
- **Threads**: if the video is over 5:00, post a **text-only thread** (never skip, never truncate).
- X: one long post. Facebook: Reel if it accepts the full video, otherwise a regular page video; never truncate.
- YouTube: title from catalog (≤100 chars), description verbatim (≤5,000, "et cetera" cut). Never click Verify.

## 4. Visuals (memo 109 onward)
- Random photo **or** video from the Studio photo pool (`~/tmp/vm-posts/photo-pool/`, NudeNet-filtered, global no-reuse ledger, even spread).
- Video clips are **muted** and **looped to the full memo length**; Edgar's voice is the audio; the **verbatim text overlay** runs on screen. 1080p.
- No nudity of any kind: no nipples, no buttocks, no artistic nudes.
- Videos only (no text-only posts except the Threads >5:00 rule).

## 5. Pacing and stops
- Minimum spacing per platform (engine default 8 min).
- **Batch of 200 memos → 8-hour break** (engine also enforces 100 posts/platform → 8 h break). Batch 1 runs from 134 with cap 200; after batch 1 a six-day break.
- Every 10 memos: reconcile all platforms and catch up laggards before the next ten; no platform drifts >10 memos behind.
- **Rate limit / warning / block / verification prompt → stop that platform and archive its backlog**; when the limit lifts, catch up at **10 per day for 6 days**. Never force a rate-limited platform.
- Mini keeps the 5 GB free-disk floor; never stage large media on the Mini when it is below it.

## 6. Reporting
- One **8-platform rundown per memo**, only once the memo is live on every non-rate-limited platform: each platform with its link or the reason it is missing. Sequential memo order. No piecemeal updates, no second rundown for an already-reported memo.

## 7. Playable commands
- `AGNG app: post next` → next 1 memo in order.
- `post next N` → next N memos.
- `post <memo#>` → that memo only, after preflight (refuses held/posted).
- `post the 200 memos` → a 200-memo batch from the current start, then the 8-hour break.

## 8. Voice engine — ElevenLabs AI Creator (added 2026-12-03, write-forward)
- All **generated** video/podcast voiceover (AGNG/Spark text-to-video, narrated posts, podcast intros/outros, narrated episodes) uses **ElevenLabs AI** (Edgar's Creator subscription, via Chrome), **female or male, French or English as specified**. This replaces the older macOS Daniel TTS rule for generated audio; the earlier text stays in history.
- **Voice memos keep Edgar's original recorded voice** (including `109+`) unless Edgar explicitly asks to re-voice a specific memo. Captions stay verbatim.
- Details: `docs/SOP-ELEVENLABS-VOICE.md`; defaults in `data/voice-config.json` (`python3 scripts/vmb.py voice`).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI discl

... [truncated at 6000 chars; see source file]

---

## bot-repos/voice-memo-bot/docs/SOP-ELEVENLABS-VOICE.md

# SOP — ElevenLabs AI Creator Voice (standing, 2026-12-03)

Source: Edgar de la Cruz, group-chat instruction 2026-12-03 (America/Detroit): "from now on all voices use female/male voices, French or English as specified, from ElevenLabs AI. I have a Creator-level subscription; use it through Chrome to make voices for all videos and podcasts moving forward."

## Rule
1. **Generated voiceover** — every generated video or podcast voiceover (AGNG/Spark text-to-video, narrated posts, podcast intros/outros, narrated or generated episodes) uses **ElevenLabs AI**: Edgar's **Creator** subscription, operated **through Chrome** (signed-in session on the host that renders; never extract cookies/tokens, never type or store the password, no API key in git).
2. **Voice choice** — **female or male, French or English, as specified** per job. If a job does not specify gender/language, ask Edgar (or the requesting lane) before generating; do not guess.
3. **Replaces** the older macOS **Daniel** TTS (`say`) rule for AGNG/Spark text-to-video and any generated podcast/video audio (CONTEXT-FORK.md §3 "Daniel voice"). The old rule stays in history; this SOP supersedes it going forward (write-forward, nothing deleted).
4. **Exception — Edgar's own voice memos** (all memos, incl. the Poetic Voice Memos from `109+`): keep **Edgar's original recorded voice**. Do **not** re-voice a memo unless Edgar explicitly says so for that memo. Memo captions stay the verbatim transcript.
5. **Spanish/other text** stays verbatim; only French and English are generated voices unless Edgar specifies otherwise.
6. **Credentials/limits** — Creator plan has a monthly character quota; check the remaining quota in Chrome before a batch; if it runs low, stop and report (never switch silently to another TTS engine).
7. **Provenance** — record per generated clip: date, voice name, gender, language, source text hash, output file SHA-256 (append to the lane ledger; never overwrite rows).
8. **Config** — `data/voice-config.json` carries these defaults; `python3 scripts/vmb.py voice` prints them.

## Applies to
All apps on all hosts (Studio, Mini, Air, box): voice-memo-bot, edgars-life-feed, AGNG Posting, Spark capsules, podcast lanes, GbotAR0 apps. Each app/lane records this SOP in its own SOP/MO/Master Task List/memory/git tree (write-forward).

## Status
Integrated in `voice-memo-bot` (this file, `SOP.md` §8, `CONTEXT-FORK.md` addendum, `data/voice-config.json`) and `edgars-life-feed` (`SOP-VOICE.md`). No Chrome/ElevenLabs login was performed by this change.

