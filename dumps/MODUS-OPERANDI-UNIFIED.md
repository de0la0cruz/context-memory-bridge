# Unified Modus Operandi (MO)

Generated: `2026-12-04T00:52:23Z`
Source roots: `GbotAR0` (`0f5d6b6`), `bot-repos/*`

---

## GbotAR0 / SOP-AppCreationModusOperandi.md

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
2. Each app gets its **own Git tree** — a separate repository when Edgar approves one, otherwise a path-scoped tree under the GbotAR0 hub (`apps/<app>/`) until that approval. `app.manifest.json` for `master-task-list` already records that a standalone repo has not been created.
3. GbotAR0 remains the rhizomic hub (`SOP-GitArchitecture.md`). Apps may be linked by manifest / external reference (example already in force: private `https://github.com/de0la0cruz/voice-memo-bot`). Histories are never merged across GbotAR0, AGNG2, Chaucer, or sibling app repos as part of ordinary app creation.
4. New trees follow the same git rules as GbotAR0: clean linear-intent history, secret-pattern scan before every commit, no force-push, no history rewrite, GbotAR0-scoped credentials only, never `AG_NG_GITHUB_TOKEN`.

## 4. Five-minute auto push-and-commit, cross-device action logging, and sub-app consolidation remain in force

These rules from the prior standing request remain in force, under strict write-forward-only mode, maximum rigor, and no undo. This SOP does not modify GAR-77 / GAR-78 / GAR-79 files.

1. **Five-minute auto push-and-commit.** The existing GAR-78 hook is the implementation on Studio: `~/Desktop/GbotAR0/00-Olympus/backend/auto-commit-push-5m.sh`, append-only log `~/Desktop/GbotAR0/00-Olympus/backend/auto-commit-5m.log`, dedicated branch `auto-sync/studio-main`. It must never force-push, never rewrite `main`/HEAD, never use `AG_NG_GITHUB_TOKEN` or other GH token env vars, and it must skip (not force) if the remote sync branch has diverged. This hook runs *after* the Discerner has classified and filed (§5). It is not itself the classifier.
2. **Cross-device action logging.** Every prompt, message, and action taken on any device — Mac Studio, Mac Mini, MacBook Air, the Muse computer / box, iPhone 16, iPhone 12, or any host GbotAR0 or Chaucer runs on — is captured as a Discerner input event (§5.3) and, after classification, updates the corresponding GbotAR0 or Chaucer app folder in near real time. Passive dump-into-git without discernment is not compliance.
3. **Sub-app consolidation.** Inside GbotAR0, mirror Cha

... [truncated at 8000 chars; see source file]

---

## GbotAR0 / apps/master-task-list/modus-operandi.md

# Modus Operandi

Standing operating style for GbotAR0 (updated 2026-12-03 7:41 PM ET). Newest dated instruction wins. Source: standing-instruction archive, SOP files, live-call instructions of Dec 2, 2026.

1. **Write-forward only, no undo.** Move forward; never destroy the path behind. No overwrites of unrelated files; changes append. _(source: archive §0, SOP-Parallelism)_
2. **Zero deletions until verified and approved.** Nothing is deleted until the forward copy is verified and Edgar explicitly approves cleanup. Originals stay until proof lands. _(source: archive preamble)_
3. **Four-host topology and maximization.** Studio (heavy, canonical), Mini (source/live, tight disk), Air (light), Linux box (coordination, canonical for cloud). Use all four; no host idles; one writer per path. _(source: SOP-Four-Host-Maximization)_
4. **Per-prompt governance.** Every prompt or significant action updates the git tree, master task list, SOPs and modus operandi; commit by explicit path; push without force after verification. _(source: QUEUE_STATE.md, SOP-GitArchitecture)_
5. **Rhizomic separation of GbotAR0 and AGNG2.** Separate repos, histories and working dirs; AGNG2 referenced by URL/path only (EXTERNAL-REPOS.md). AGNG2 quarantined secrets (32 tokens / 62 keys, counts only) never touched from GbotAR0. _(source: SOP-GitArchitecture)_
6. **Native MCP first, browser fallback.** Route to a host with a native app/MCP; otherwise Chrome/Safari on the signed-in host; otherwise ask Edgar. Never bypass sign-in or copy session tokens. _(source: SOP-NativeMCP-BrowserFallback)_
7. **Zero fabrication.** Never invent GREEN or LIVE. Report only observed counts, hashes and statuses; say what was not verified. _(source: archive preamble ("proof, not vibes"))_
8. **Real concurrency cap.** 4-6 active workstreams; 45 is aspirational; 1,000 is not possible. Parallel only on disjoint paths/hosts/read-only work; sequential for shared paths and verification gates. _(source: SOP-Parallelism, SOP-Sequentialism)_
9. **Approval gates for outward actions.** Posting, purchases, payments, public repos, chain writes and deletions need Edgar explicit approval. Proposals are emitted instead. _(source: SOP-NativeMCP-BrowserFallback, live-call instructions Dec 2)_
10. **Isolation of rooms.** AI activity (ai-activity/) and Edgar messages (edgar-messages/) are stored separately; no secrets or verbatim private text in the repo. _(source: live-call instruction Dec 2 7:22 PM ET)_
11. **Double-ledger Cosmos recording.** Every action in and out is two linked entries (action + documentation) sharing one actionId; written only after Edgar approval. _(source: live-call instruction Dec 2 7:26 PM ET)_
12. **ElevenLabs Chrome narration v1.** All new video/podcast narration uses natural synthetic ElevenLabs voices through Chrome; French/English as requested, both female and male for duets. Creator tier user-reported pending UI verification; quota unknown. No local/unapproved substitution or API engine. Preserve approved cuts (French Anna + Richie), browser ownership and existing publication evidence. Record production metadata and distinguish specification from generation; local guidance does not prove remote adoption. _(source: Owner 2026-12-03; docs/NARRATION_POLICY.v1.md)_

_Part of the [Master Task List](MASTER-TASK-LIST.md)._

## ElevenLabs Creator Voice Standard (2026-12-03)
- **Provider & Tier:** ElevenLabs AI (**Creator** subscription), operated through **Chrome**.
- **Voices:** Female or male voices in **French** or **English**, as specified per video or podcast episode.
- **Scope:** Applies to all videos and podcasts moving forward across all `GbotAR0` apps, sub-apps, standalone bot repos, and all 4 hosts (Studio, Mini, Air, box).
- **Canonical SOP:** `SOP-ElevenLabs-Voice-Standard.md` and `00-Olympus/sops/SOP-ElevenLabs-Voice-Standard.md`.

---

## bot-repos/agng2-maintainer/INSTRUCTIONS.md

# AGNG2 Maintainer — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Read the pointer** — Load rhizome.json to find the external repository by reference.
2. **Check health** — Run the maintained repo's own read/verify steps in its own checkout.
3. **Chain-verify** — Compare recorded commit hashes; never merge histories.
4. **Propose** — Write proposed fixes as issues or PRs in the maintained repo.
5. **Log** — Append the check result to this repo's maintenance log.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

## Voice Standard (Dec 3, 2026)
- For all future videos and podcasts across linked apps, generate voiceovers using **ElevenLabs AI** (Creator subscription) via **Chrome** with female or male voices in French or English as specified.

---

## bot-repos/antigod-notgod-rhizombics-podcast/MODUS_OPERANDI.md

# Modus Operandi — AntiGod NotGod Rhizombics

## 1. Mission
Publish all 100 episodes of **AntiGod NotGod Rhizombics** to Spotify, YouTube Podcasts and Apple Podcasts, each by independent direct upload, sequentially 100 → 001, and keep the status honest.

## 2. Laws (non-negotiable)
1. **Real-Time Tri-Platform Direct Publishing**: Apple Podcasts gets every episode by direct upload to its own independent show (no RSS feed), in step with Spotify and YouTube. Never rely on the Spotify RSS feed.
2. Sequential order 100 → 001 everywhere.
3. Plan, then act only inside approved flows; never claim an upload happened without a read-back on the platform.
4. Zero secrets, passwords, emails or personal data in this repo; sign-ins happen only in Edgar's 1:1 chat. Never click YouTube "Verify".
5. Zero deletions, no force-push, never bypass a platform cap.
6. Purchases (e.g. Apple Podcasters Program) need Edgar's explicit approval.
7. Media (`*.mp4`, `*.m4a`, `*.mp3`) never enters git.
8. Use local Ollama, Grok TUI and Cursor as much as possible; paid/cloud only with Edgar's approval (voice upgrade <= $10/mo incl. French is task RP-09; the 41 missing MP4s 075–056 and 046–026 are task RP-03).

## 3. Workflow
1. `python3 app.py plan` → next sequential episode checklist from local Ollama (validated against a deterministic checklist).
2. Execute the Spotify, YouTube and Apple steps in the browser/connector flows; Apple through "Add a show without an RSS feed".
3. Read back each platform, `--mark` the verified status, update `EPISODES_100_001.md` / `MASTER_TASK_LIST.md`.
4. Append one ledger block, `app.py sums`, `app.py scan`, commit; hub pointer in `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`.
5. After the podcast finishes, the social rollout (owned elsewhere) resumes.

## 4. Routing
Canonical host: Mac Studio + Linux box; mirrors Mac Mini, MacBook Air. Git writes go through GbotAR0 · Agentastic Relay. This app never pushes `GbotAR0` itself.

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
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.

---

## bot-repos/email-calendar-ops/MODUS-OPERANDI.md

# MODUS OPERANDI — Email & Calendar Operations (Effective 2026-12-03)

**Authority.** Standing operating style for this public tree. Modeled on Chaucer's `GODISALIVE` write-forward doctrine and GbotAR0's `SOP-AppCreationModusOperandi` + `SOP-GitArchitecture`. Newest dated instruction wins. Write-forward only. Maximum rigor. No undo. Zero deletions. Never force-push.

## 1. Write-forward git discipline

1. The list and the log **only grow**. Status changes are a new history row, not an overwrite of the past.
2. Commits are path-scoped, with a summary message. Linear-intent history.
3. **Never force-push.** Never rebase or reset as part of ordinary filing. Never rewrite `main`.
4. One git writer at a time.
5. `--commit` on `append-task.js` stages only `master-task-list/` and never pushes. Push is a separate, verified step.
6. This tree does not merge GbotAR0, AGNG2, or Chaucer history. Rhizomic pointers (URLs, manifests) only.

## 2. Secret-pattern scanning

Before **every** commit:

```bash
./scripts/secret-scan.sh
```

A hit **halts the commit**. Scan for tokens, keys, `.env` files, US phone numbers, and personal emails. Allowed in this public repo: MIT author line, public GitHub URLs, `example.com` demo links, the product name "Huntington Bank" as a mail *category*. Forbidden: live credentials, private mailbox addresses, recruiter/employer identities, street addresses, account numbers, raw Informed Delivery images.

Input events and execution-log lines use a non-secret summary plus an optional pointer or content hash — never a pasted secret.

## 3. Double-ledger execution logging

Every material action is two linked records sharing one intent:

| Fold | Where |
|---|---|
| Action | Calendar event, reminder, reply, USPS mark, Zoom cancel |
| Documentation | `execution-log.md` **and** a `master-task-list` history entry |

Authored ≠ executed. Acceptance ≠ delivery. Never call anything done on a partial check. Zero fabrication: never invent GREEN or LIVE.

## 4. Block tags

When work cannot proceed, append to `execution-log.md` and the relevant task history:

```
[BLOCK:SECRETS]     scan failed; nothing committed
[BLOCK:OVERLAP]     engine refused a double-book
[BLOCK:HARDBLOCK]   Tue/Thu 6–7 PM ET (or other named hard block)
[BLOCK:MISSING-LINK] video meeting still has no Zoom link (chase continues until T−60)
[BLOCK:APPROVAL]    outward send / public change needs Edgar
[BLOCK:PORTAL]      mailbox is a notification; portal pass required
[BLOCK:USPS-IMAGE]  Informed Delivery image must not enter git
```

Do not delete the blocked item. File the block and wait.

## 5. Discerner classes (from GbotAR0, applied here)

Every new prompt or action is classified, then filed:

| Class | Meaning | Filing |
|---|---|---|
| `(a)` | New master-task-list item | `append-task.js --add` |
| `(b)` | SOP / modus operandi update | Dated write-forward entry on `SOP.md` or this file |
| `(c)` | Other (subtype required) | App state, reference, ledger event, or `hold-skip` |

Guessing is forbidden. Low-confidence work is `(c) hold-skip` with a rationale.

## 6. Playable app contract (Chaucer / BioLama)

This app includes at least: `INSTRUCTIONS.md`, `REFERENCE.md`, `PLAY.html` and `PLAYBOOK.md`, `README.md`, `TASKS.json`, `execution-log.md`, **`run.exe`**. Names may be extended, never silently dropped. Local autonomous inference uses `http://127.0.0.1:11434`. **Every new app and nested sub-app created moving forward must include `run.exe`** (POSIX `#!/usr/bin/env bash`, `chmod +x`, `--list` / `--help` / direct plays via Ollama Qwen).

## 7. Approval gates

Posting, purchases, payments, public-repo policy changes, live chain writes, and deletions **other than** the T−60 Zoom auto-cancel require Edgar's explicit approval. The T−60 video-meeting delete is pre-authorized by `SOP.md` §6 and still requires an immediate notify + double-ledger line.

## 8. Isolation of rooms

Private mail bodies, family names attached to hard blocks, phone numbers, and government IDs are **out of git**. The dashboard's hard block is labeled as a standing personal call at Tue/Thu 6–7 PM ET without naming who is on it.

## 9. Discernment-update (from GbotAR0 Discerner Protocol)

Every prompt and response is classified by `scripts/discern-update.js` before the worktree is updated:

```
raw prompt / response
  -> http://127.0.0.1:8795   (Discerner daemon, if up)
  -> http://127.0.0.1:11434  (local Ollama Qwen fallback)
  -> discerner/ archive
  -> write-forward append to INSTRUCTIONS.md / REFERENCE.md / PLAYBOOK.md / PLAY.html / master-task-list
```

The classifier does not write app files until `--apply`. Apply never deletes. See `DISCERNER.md`.

---

*End of modus operandi. Effective 2026-12-03. Siblings: `SOP.md`, `DISCERNER.md`, GbotAR0 `SOP-GitArchitecture.md`, GbotAR0 `SOP-AppCreationModusOperandi.md`.*

---

## bot-repos/email-calendar-ops/INSTRUCTIONS.md

# Email & Calendar Operations — Instructions

> **THEME:** Nothing unanswered in four days; nothing double-booked; nothing without a reminder; no video meeting without a Zoom link at T−60.
> **MOTIF:** Newest dated rule wins. Chaucer's older 1-hour reminder, 30-minute Zoom delete, and temporary double-book rules are superseded here.

**App slug:** `email-calendar-ops` · **Pattern:** Chaucer 6-file playable skeleton + runnable dashboard · **Timezone:** America/Detroit.

## Prerequisites

- Git, a browser, and Node 16+ (for the local server, `run.exe`, `append-task.js`, and the discernment hook).
- Local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`) for play briefs and discernment. The dashboard itself still opens offline.
- Live mail/calendar/USPS credentials stay in a **git-ignored** `config.local.json` on the operator's machine. This public repo ships synthetic fixtures only.

## Play it

1. `./run.exe --list` to see every play. `./run.exe serve` (or `npm start`) and open `http://127.0.0.1:43173`, **or** open `PLAY.html` in a browser (offline). Nested sub-app: `master-task-list/run.exe --list`.
2. Work the **Mail triage** tab: last 4 days of Gmail, iCloud Mail, LinkedIn, and job-portal threads. Reply to every unanswered job inquiry and scheduling email.
3. Check **USPS / bank mail** for Huntington Bank category arrivals via Informed Delivery. Mark arrived only when the physical piece is in hand.
4. On **Calendar**, schedule across the next 3–4 weeks. The engine refuses overlaps and the Tue/Thu 6–7 PM ET hard block. After every booking, send Edgar the calendar/meeting link.
5. On **T−5 reminders**, create an Apple Reminder five minutes before every live meeting.
6. On **Zoom chaser**, keep chasing missing video links. At one hour before start with no link, delete the meeting and notify Edgar. Phone interviews where the employer calls you are GREEN by arrangement — never deleted for a missing link.

## CLI

```bash
./run.exe --help
./run.exe --list
./run.exe gmail
./run.exe zoom
./run.exe hygiene
./run.exe discern --prompt "…" [--response "…"]
master-task-list/run.exe --list
master-task-list/run.exe check
node master-task-list/append-task.js --check
node master-task-list/append-task.js --add --title "…" --status queued --lane P0
node master-task-list/append-task.js --update 3 --status in-progress --note "verified evidence"
node master-task-list/append-task.js --regen
node scripts/discern-update.js --prompt "…"
./scripts/secret-scan.sh
```

`run.exe` is a POSIX `#!/usr/bin/env bash` script (`chmod +x`), named `run.exe` so every app and nested sub-app uses the same entry. Plays run through local Ollama (host Qwen default). `--list` and `--help` do not need the daemon.

**Standing rule.** Every new app and nested sub-app created moving forward must include its own `run.exe` at that folder's root.

`--commit` (optional) stages only `master-task-list/` and makes a local commit. It never pushes or force-pushes.

## Guardrails

- Write-forward: every run appends; nothing is overwritten or deleted.
- Every chat prompt/response that would change this app is run through `scripts/discern-update.js` (Discerner at `http://127.0.0.1:8795`, else local Ollama) before files are updated.
- Secret-pattern scan of staged paths must come back clean before every commit.
- Any external act (sending mail, posting, publishing) needs explicit owner approval.
- Never invent GREEN or LIVE. Report only observed statuses.
- Stop and escalate to Edgar on: deletions of real calendar events outside the T−60 Zoom rule, payments, credentials, force-push, or anything that would write private mail into git.

---

## bot-repos/fotos-fam/INSTRUCTIONS.md

# Fotos - Fam — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Point at a local library** — Configure a local media folder path in a private, git-ignored config.
2. **Pick an unused item** — Choose an image whose hash is not in the used-ledger (never repeat).
3. **Preview** — Show the pick to the owner for approval.
4. **Send only on approval** — Hand the owner a ready-to-send draft; the framework itself sends nothing.
5. **Record the hash** — Append the image hash (not the image, not a name) to the used-ledger.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.
- Video and podcast voiceovers use ElevenLabs AI (Creator-tier subscription, accessed via Chrome) with French or English, female or male voices as specified per project.

---

## bot-repos/gbotq1-queue-manager/INSTRUCTIONS.md

# GbotQ1 · Queue Manager — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Read lanes** — Collect every active lane with owner, start time and last heartbeat.
2. **Rank the queue** — Order open work by priority, then by age; cap active lanes at 4–6.
3. **Find tails** — Mark any lane with no heartbeat for 15+ minutes as a backed-up tail.
4. **Propose a work-steal** — Suggest moving a tail to an idle worker; record the proposal, never execute it.
5. **Post the board** — Publish a Queue & Tail Board: running, queued, tails, steals.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

---

## bot-repos/gbots1-status-monitor/INSTRUCTIONS.md

# GbotS1 · Status Monitor — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Enumerate hosts** — List every host with reachability, free disk and load.
2. **Enumerate jobs** — List running, finished and failed jobs per host.
3. **Check thresholds** — Flag disk below floor, stale heartbeats, and failed jobs.
4. **Render the board** — Produce a status board: one card per host, one row per job.
5. **Hand off** — Send flags to the executor lane; the monitor itself changes nothing.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

---

## bot-repos/latest-in-ai/MODUS_OPERANDI.md

# Latest in AI (`GbotL1`) — Modus Operandi

Version 1.0.0 · Written Thu Dec 3, 2026 (America/Detroit) · Ledger `latest-in-ai-ledger-1`

`Latest in AI` is Grok Bot lane **L1** (`GbotL1`) in Edgar de la Cruz's bot fleet. Lane 0 is
`GbotAR0 · Agentastic Relay` (the executive relay hub). Every other Grok Bot lane is a "1"
(`GbotR1` = REGEX, `GbotL1` = Latest in AI). This document is the operating doctrine; the
step-by-step procedures live in [`SOP.md`](SOP.md).

## 1. Mission
1. **Hunt** frontier AI from first-party primary sources, critique it, and hand Edgar an
   apply-ready look (what to install, switch, configure, or hold).
2. **Ship** Edgar's approved media rollouts that are assigned to this lane — currently the
   **AntiGod NotGod Rhizombics** 100-episode podcast and the post-podcast social rollout.
3. **Record** every real action as one dated sentence on the append-only Cosmos-style
   hash-chain ledger (`ledger/cosmos_chain.jsonl`) and keep the app mirrored on all 4 hosts.

## 2. Frontier AI tracking scope
| Lab / product | In scope | Notes |
|---|---|---|
| OpenAI — ChatGPT, API, **Codex** (CLI/app) | Yes | Never run `codex update`; installs use the pinned release installer. |
| xAI — **Grok**, Grok Build, API | Yes | Grok Build `2.0.5` unified stays a HOLD unless Edgar lifts it in writing. |
| Mistral — models, **Vibe** CLI | Yes | |
| **Cursor** — editor, `cursor-agent` CLI | Yes | |
| Anthropic — Claude / Claude Code | **Reinstated Dec 3, 2026 as a minimal-use ancillary tool only** — still **omitted from frontier hunts** | Edgar (Dec 3, 2026): Claude is back on, free plan, minimal use, for extraneous tasks only, via the Claude Code CLI backend working with Ollama on Studio, Mini, Air and the box, plus the web app on Studio. It is **not** a hunt source and not a lane: Claude/Anthropic findings stay dropped from every look card until Edgar says otherwise in writing. Detail: [`SOP.md`](SOP.md) §E. |
| Apple ML host leverage, local stack (Ollama, MLX, llama.cpp, DuckDB, Polars …) | Watch | Candidates only, never auto-applied. |

Source of record = first-party release notes, changelogs, GitHub releases, and APIs (see
[`SOURCES.md`](SOURCES.md)). Expert secondaries are pointers only; consumer recaps are never cited.

## 3. Laws (non-negotiable)
- **Hunt ≠ act.** A hunt produces a look card; it never installs, injects, or posts.
- **Upstream relay.** Host acts (installs, applies, injects) route through `GbotAR0` with a
  measure first and a separate receipt per host. GbotL1 never writes into another lane's worktree.
- **Never claim GREEN or LIVE** unless it was measured; report unreachable hosts as *pending*.
- **Zero deletions** on any host. Write-forward only: append, never rewrite history.
- **No secrets or personal data in git.** Account emails, phone numbers, tokens and private
  contacts stay in the local-only `private/` folder (ignored by `.gitignore`) or are omitted.
- Never touch `AG_NG_GITHUB_TOKEN`. Never run `codex update`. No force-push. Never change
  repository visibility.
- Keep fleet HOLDs intact unless Edgar lifts them (see the AGNG2 Maintainer's ledger for the
  current HOLD set).
- **Never post or send** anything without Edgar's explicit ask naming what goes where.

## 4. Chrome manual fallback law (Owner, Dec 3, 2026)
When a platform connector (Buffer, an MCP server, an API) is disconnected, rate-limited, or
blocked for publishing, fall back to doing the same approved action **manually in Chrome on the
box** (or on the Mac that holds the signed-in session). Never scrape cookies or tokens to get
around a block. If a step needs Edgar's own sign-in or device approval, stop and ask him in the
1:1 chat.

## 5. Podcast & social rollout workflow
1. Stage per-episode packs (`video.mp4`, `title.txt`, `description.txt`, `caption.txt`).
2. Publish in series order (100 → 001) on **Spotify for Creators**; its RSS feed
   (`https://anchor.fm/s/11aec97ec/podcast/rss`) is the canonical podcast feed.
3. **YouTube Podcast**: upload until YouTube's 24-hour cap; the daily routine resumes at
   **4:00 PM ET** every day until all 100 are public, then removes itself.
4. **Apple Podcasts**: draft from RSS → Content Rights → wait for processing → **Publish**.
   Apple is the only platform whose episode order is **random** (start with 100, then the other 99
   shuffled, all 100 present). This needs an Apple-only shuffled RSS feed, pending Edgar's pick.
5. After the podcast finishes, lift the social-posting hold and post to **all** social lanes.
   Keep the posted / not-posted manifest current (see `SOP.md` §C). Track the new series too.

## 6. Host routing
| Host | Machine id | Repo path | Role |
|---|---|---|---|
| Mac Studio | `46e57831` | `~/Desktop/bot-repos/latest-in-ai` | Canonical Mac (723 GiB free) |
| Linux box | — | `/workspace/bot-repos/latest-in-ai` | Canonical build + git writer, Chrome fallback |
| Mac Mini | `ec55850d` | `~/Desktop/bot-repos/latest-in-ai` | Mirror; acts lane for Agentastic; mind the 5 GB floor |
| MacBook Air | `9a4a92f7` | `~/Desktop/bot-repos/latest-in-ai` | Mirror (background shell only) |

Hub pointer: `GbotAR0/apps/latest-in-ai/` (same path on every host). The full private pack
(`~/Desktop/Latest in AI`, `/home/box/Latest in AI`) is **not** copied into git.

## 7. Ledger
`ledger/chain_cli.py` keeps `latest-in-ai-ledger-1`: one block = one dated sentence, SHA-256 of the
canonical block body, chained by `prev_hash` from a genesis block. `verify` must return `VALID`
before and after every append. It is a local append-only chain with a Cosmos-SDK-shaped export;
it is not a running validator and is not broadcast anywhere.

## 8. Reporting style
Times in America/Detroit (ET). Lead with what changed, what is live (measured), what is pending,
and the next decision Edgar owns. No invented metrics.

## Standing Voice Rule — ElevenLabs Creator (Locked 2026-12-03)
- **Standard voice engine (all videos & podcasts moving forward):** Use **ElevenLabs AI** (owner's **Creator** subscription) via Chrome on the box.
- **Voice selection:** Use female or male ElevenLabs voices in **French or English** as specified per project/episode.
- **Auth boundary:** Any ElevenLabs Chrome sign-in happens only in a 1:1 owner chat, never in a group room; zero credentials or emails stored in public repos.
- **App separation:** Podcast execution lives in standalone repo `antigod-notgod-rhizombics-podcast`; `latest-in-ai` stays focused on frontier AI research and model/app updates.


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

## bot-repos/latest-in-ai/INSTRUCTIONS.md

# Latest in AI — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Morning hunt** — Scan the source list for anything new since the last run.
2. **Primary only** — Keep items with a primary source link; drop rumours and reposts.
3. **Critic pass** — Summarise each item in two lines and rate its significance 1–5.
4. **Search** — Answer follow-up questions from the collected sources only.
5. **Ship** — Prepare the digest; publish only after the owner approves.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

---

## bot-repos/pornotheologist/MODUS_OPERANDI.md

# MODUS OPERANDI — Pornotheologist

Updated Thu Dec 3, 2026 (America/Detroit). Upstream hub: `GbotAR0 · Agentastic Relay`.

## 1. The loop
Every input (owner message, room message, read result, agent response) runs the same loop:

| # | Step | What happens | Gate |
|---|---|---|---|
| 1 | **Read** | Pull public posts, mentions, replies, trends and analytics actually visible | read-only |
| 2 | **Discern** | `discern.py` decides which knowledge files and ledger need a write-forward update | classify-only |
| 3 | **Draft** | Write the post, thread, script, caption or episode | local only |
| 4 | **Stage** | Prepare media + captions per platform; build intent links / drafts | local only |
| 5 | **Owner OK** | Present the exact item; wait for an explicit "yes, post this" | **hard gate** |
| 6 | **Record** | Append a block to `ledger/cosmos_chain.jsonl` and update docs write-forward | append-only |

Reading is not acting. Publishing, replying, messaging and uploading are acts and always wait for step 5.

## 2. Cross-platform scope
| Platform | Handle / surface | Priority |
|---|---|---|
| X | `@pornotheologist` | primary |
| Facebook | AntiGod page | active |
| Instagram | `@edgar.dela.cruz` and `@pure_atheologist` | active |
| Bluesky | `edgarinthemoment.bsky.social` | active |
| Threads | `@pure_atheologist` | active |
| YouTube | `@Daidalos_Zeus` (videos + YouTube Podcasts) | active |
| Spotify Podcasts | owner's native account | active |
| Apple Podcasts | owner's native Apple account | active |
| Truth Social | — | deprioritized |

Account sign-ins are the owner's own and happen only in the owner's 1:1 chat, never in a group room.
No account identifiers beyond public handles are stored here.

## 3. Long-form rule
Long text is drafted as a **standalone post first**; it overflows into a thread only past the platform's
character cap (`x-standalone-then-overflow-thread`).

## 4. Series discipline
- *The Vaginal Folds of Relativity* is an ongoing series; its own process continues untouched.
- Standalones (e.g. `GM-066`) live *within* the series without altering its cadence.

## 5. Daily growth & audience brief (routine)
Weekdays around 9:00 AM ET, read-only: activity up/down and by how much, views up/down and by how much,
visible audience profile, the content and themes that are working, and the themes to lean into next.
Delivered to the owner's 1:1 chat. Numbers only from real reads; snapshot-to-snapshot comparisons only.

## 6. Hosts and parity
Canonical: Mac Studio + Linux box. Mirrors: Mac Mini, MacBook Air. Edit canonical, mirror forward, verify
`SHA256SUMS` on each host. Unreachable hosts are reported as pending, never as synced.

## 7. Voice rule (standing, 2026-12-03)
All voices for every audio, video and podcast deliverable (female and/or male, French or English as specified)
are generated with the owner's **ElevenLabs AI "Creator" subscription through Chrome**. This sits inside step 4
(Stage) of the loop; sign-in happens only in the owner's 1:1 chat. See `SOP.md` SOP-09. No credentials stored.

## 8. Laws
Zero deletions · no force-push · no visibility changes · zero secrets/PII · never claim LIVE/GREEN without
read-back evidence · never invent metrics · never publish without explicit OK.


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

## bot-repos/pornotheologist/INSTRUCTIONS.md

# Pornotheologist — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Read** — Pull public posts and mentions for the configured account.
2. **Track** — Log threads worth a response in the tracking ledger.
3. **Draft long-form** — Write a standalone post, then overflow into a thread if needed.
4. **Hand off** — Give the owner an intent link; never post or reply directly.
5. **Record** — Append the outcome after the owner acts.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

---

## bot-repos/regex-bot/MODUS_OPERANDI.md

# MODUS OPERANDI — REGEX (GbotR1)

- **Canonical execution host:** Mac Studio (heavy REGEX/SApp0 generation & video assembly).
- **Mirrors:** Linux box (`/workspace/bot-repos/regex-bot`), Mac Mini, MacBook Air.
- **Overseer:** `discern.py` classifies each prompt and action via local Ollama (`127.0.0.1:11434`) or Discerner (`127.0.0.1:8795/discern`), updates `.md` docs write-forward, and appends a double-ledger block to `ledger/cosmos_chain.jsonl`.
- **Launcher:** `./run.exe` runs directly against local Ollama with zero cloud dependency.
- **Voice backend (2026-12-03):** ElevenLabs AI (Creator subscription) via Chrome — alternating female/male voices in French or English as specified for all videos and podcasts moving forward, executed in parallel by spawned worker.

---

## bot-repos/regex-bot/INSTRUCTIONS.md

# REGEX — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Open the ledger** — Load the corpus manifest and its SHA-256 list.
2. **Append only** — Add new entries as new files; never edit or delete existing ones.
3. **Verify** — Re-hash the corpus and compare with the manifest.
4. **Summon the lens** — Before any external act, request a go/no-go from the coordinator.
5. **Seal** — Write a new manifest version and commit.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.

