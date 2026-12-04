# Bot & Group Chat Context / Memory Dump (Sanitized)

Generated: `2026-12-04T00:52:23Z`

> Strict privacy gate applied: zero secrets, zero credentials, zero private PII or private family/legal records.

---

## agng2-maintainer / README.md

# AGNG2 Maintainer

A clean maintainer framework plus a rhizomic pointer to the AGNG2 codebase: reference only, zero shared history.

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License
MIT — see [`LICENSE`](LICENSE).

---

## antigod-notgod-rhizombics-podcast / README.md

# AntiGod NotGod Rhizombics — podcast publishing app (`antigod-notgod-rhizombics-podcast`)

Standalone mini-app (own Git tree) for publishing the 100-episode podcast **AntiGod NotGod Rhizombics** to Spotify, YouTube Podcasts and Apple Podcasts.
Sibling of `latest-in-ai` (frontier AI research only), `pornotheologist`, `agng2-maintainer`, `chaucer-archive`; hub folder `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`.

**Standing rule — Real-Time Tri-Platform Direct Podcast Publishing:** every episode goes up on Spotify, YouTube and Apple Podcasts by independent direct upload (Apple: "Add a show without an RSS feed"), sequential 100 → 001, with no dependence on the Spotify RSS feed.

```bash
python3 app.py status            # state, ledger, task counts
python3 app.py plan [--episode N] [--count K] [--no-llm]   # Ollama planner (http://127.0.0.1:11434)
./run.exe --list                 # shared GbotAR0 launcher; try ./run.exe podcast-plan
python3 ledger/chain_cli.py verify
python3 app.py scan              # PII / secret scan
python3 app.py check             # SHA256SUMS
```

Docs: `SOP.md`, `MODUS_OPERANDI.md`, `MASTER_TASK_LIST.md`, `TASKS.json`, `CHANNELS_AND_LINKS.md`, `EPISODES_100_001.md`, `PLAYBOOK.md`, `RHIZOME_BRIDGE.json`.
Ledger: `antigod-notgod-rhizombics-podcast-ledger-1` (`ledger/cosmos_chain.jsonl`, local hash chain; not a running validator).
Rules: zero secrets/PII/emails; media never committed; zero deletions; no force-push; purchases and sign-ins are Edgar's.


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

## email-calendar-ops / README.md

# Email & Calendar Operations

Public-ready operations app for **Edgar de la Cruz**: a four-day Gmail + iCloud Mail triage board, USPS Informed Delivery tracking for Huntington Bank category mail, a non-overlapping Apple Calendar scheduler (3–4 week horizon), a five-minute-before Apple Reminder checklist, and a Zoom-link chaser that auto-cancels video meetings still missing a link one hour before start.

Part of Edgar's open bot family, built on the **Chaucer / BioLama pattern**: every app is instruction-and-reference based and *playable*. Run `./run.exe --list` or open `PLAY.html` and operate the board offline. Demo data is synthetic. No private mail, phones, addresses, recruiter names, or credentials live in this repository.

**Standing rule:** every new app and nested sub-app ships an executable `run.exe` (POSIX bash, `chmod +x`) that lists and runs that app's plays through local Ollama.

## Open for peer review

This repository is **public** and open for review. Issues and pull requests are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files

| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run and operate the app |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAYBOOK.md` | Operator cards for each watch |
| `PLAY.html` | Playable dashboard (loads `app/`) |
| `TASKS.json` | Machine-readable BioLama task hook |
| `execution-log.md` | Append-only execution history |
| `GIT-TREE.md` | Canonical tree and write rules |
| `SOP.md` | Consolidated operating procedure (newest dated rules win) |
| `MODUS-OPERANDI.md` | Write-forward git, secret scan, double-ledger, block tags |
| `run.exe` | POSIX bash play launcher (`--list`, `--help`, any play via Ollama Qwen) |
| `master-task-list/` | Schema 1.1.0 task ledger + `append-task.js` + nested `run.exe` |
| `scripts/secret-scan.sh` | Tokens, keys, `.env`, phones, personal emails |
| `scripts/discern-update.js` | Discerner hook (`127.0.0.1:8795` / Ollama fallback) |
| `DISCERNER.md` | Classify-then-file protocol |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |

## Run it

```bash
./run.exe --list
./run.exe serve
# dashboard: http://127.0.0.1:43173
```

Or open `PLAY.html` directly in a browser. Progress is stored only in that browser.

```bash
node master-task-list/append-task.js --check
./scripts/secret-scan.sh
./run.exe --list
```

## Principles

- Write-forward only: append, never rewrite or delete history.
- Newest dated instruction wins.
- No overlapping meetings. Hard block: Tue/Thu 6–7 PM ET.
- Apple Reminder at **T−5 minutes**. Zoom-link cancel at **T−60 minutes** (phone interviews where the employer calls you are exempt).
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License

MIT — see [`LICENSE`](LICENSE).

---

## fotos-fam / README.md

# Fotos - Fam

A generic, privacy-first family photo & art workflow: pick, never repeat, approve, send.

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License
MIT — see [`LICENSE`](LICENSE).

---

## gbotq1-queue-manager / README.md

# GbotQ1 · Queue Manager

A read-only planner that tracks parallel work lanes, spots backed-up tails, and posts a Queue & Tail Board.

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License
MIT — see [`LICENSE`](LICENSE).

---

## gbots1-status-monitor / README.md

# GbotS1 · Status Monitor

A strictly read-only observer that turns multi-host job status into a live status board.

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License
MIT — see [`LICENSE`](LICENSE).

---

## latest-in-ai / CONTEXT_DUMP.md

# Context Dump — Latest in AI (`GbotL1`)

Complete, chronological, **sanitized** record of this lane (no emails, phone numbers, credentials or
private contacts). Times are America/Detroit (ET). Generated Thu Dec 3, 2026.

## 1. Identity
- Name: **Latest in AI** · lane id **GbotL1** (Grok Bot lane 1). Upstream: **GbotAR0 · Agentastic Relay** (lane 0).
- Peers: REGEX (`GbotR1`), AGNG2 Maintainer, pornotheologist, Fotos - Fam.
- Private pack: `~/Desktop/Latest in AI` (Mini) and `/home/box/Latest in AI` (box), version `0.3.4-micro-wed`
  (`bin/hunt-morning`, `bin/hunt micro|daily|weekly|critic|search`, `bin/ship`). Not copied into git.
- Public repo: https://github.com/de0la0cruz/latest-in-ai · hub pointer `GbotAR0/apps/latest-in-ai/`.

## 2. Timeline
| Date (ET) | Event |
|---|---|
| 2026-09-10 | Pack exported (look-pin version 0.3.3 → 0.3.4); hunts begin (daily briefs from Sep 10). |
| 2026-09-23 | Edgar stops the nightly look; **Wednesday-only full scan** at 4:52 AM ET; micro mornings parked; Monday weekly synthesis kept. |
| 2026-11-24 | Apply-ready update brief (Mistral · OpenAI/Codex · Grok/xAI · Cursor). **Claude dropped** from hunts. GbotAR0 APPLY sent for Studio + Mini in parallel (Codex 0.172.0 w/ 0.171.0 fallback, Vibe 3.1.5, Grok Build 1.0.92, latest Cursor CLI), separate receipt per host required. |
| 2026-11-25 | Edgar corrects the APPLY: newest Codex alpha on Studio and Mini (fallback 0.172.0), Codex default GPT-6.2 Astra at highest effort, agent stays on Grok. Tuesday 4:00 PM ET app-search routine added. AGNG Rhizome 100 videos zipped (100 × 9:16 shorts). |
| 2026-11-25 → 12-02 | Wednesday full looks: gap HOLD, acts nothing (S13B human holdout), Claude Code findings omitted. |
| 2026-12-02 | Hub sub-app `GbotAR0/apps/latest-in-ai/` created (GAR-53). |
| 2026-12-03 ~09:58 | **Rhizome 100–076 social complete** on X `@pornotheologist`, Bluesky `@edgarinthemoment`, IG `@pure_atheologist` (revoiced Ava; IG 093–076 posted manually in Chrome after Buffer lost IG auth). |
| 2026-12-03 | Public repo scaffold `22274ef` (GAR-86). Podcast **AntiGod NotGod Rhizombics** created on Spotify; **100–076 live (25/100)**; RSS active. Chrome manual fallback law set by Edgar. |
| 2026-12-03 | YouTube Podcast playlist created on `@Daidalos_Zeus`; **100 and 099 public**; daily cap hit on 098; daily **4:00 PM ET** routine set for 098–001. |
| 2026-12-03 | Apple Podcasts Connect **draft created** from RSS; Content Rights saved; waiting on processing to Publish. Spotify show followed on Edgar's account. |
| 2026-12-03 15:41 | Commit `50b1fc0`: `podcasts/rhizombics/` docs + `TASKS.json` (`rhizombics-100`). |
| 2026-12-03 | Edgar (group chat): save rate-limited work for tomorrow; after the podcast, lift the social hold and post everything everywhere with a posted/not-posted list; track the new series; keep Claude omitted for now (may return as an ancillary helper); build this app with a full context dump, Modus Operandi, master task list and ledger, mirrored to Studio, box, Mini and Air and linked under GbotAR0. |
| 2026-12-03 | This app v1.0.0: docs, `ledger/` (`latest-in-ai-ledger-1`), `app.py`, manifest; pushed and mirrored (see ledger). |
| 2026-12-03 | **Policy change (Edgar, group chat):** Claude / Claude Code **reinstated as a minimal-use ancillary tool** — free plan, extraneous tasks only, CLI backend working with Ollama on Studio, Mini, Air and box, plus the web app on Studio. Claude/Anthropic remain omitted from frontier hunts. Audit: Claude Code present on all 4 hosts (box 2.1.270, Studio 2.1.319, Mini 2.1.331, Air 2.1.268), Ollama running on all 4; Ollama env pattern documented in `SOP.md` §E. |

## 3. Standing rules & decisions
- Claude/Anthropic omitted from frontier hunts until Edgar says otherwise; Claude Code is a minimal-use ancillary tool since Dec 3, 2026 (free plan, extraneous tasks, Ollama-backed CLI; `SOP.md` §E).
- Hunt ≠ act; acts via GbotAR0 with per-host receipts; never GREEN/LIVE without measurement.
- Zero deletion

... [truncated at 4000 chars; see source file]

---

## latest-in-ai / README.md

# Latest in AI

A primary-source tracker for frontier AI labs: hunt, critique, search, ship.

**Latest in AI (`GbotL1`) v1.0.0** — Grok Bot lane L1, upstream to `GbotAR0 · Agentastic Relay`.
Tracks OpenAI/Codex, xAI/Grok, Mistral/Vibe and Cursor from primary sources (Anthropic/Claude omitted
for now), runs the **AntiGod NotGod Rhizombics** podcast + social rollout, and records every action on the
append-only hash-chain ledger `latest-in-ai-ledger-1`.

## Quick start
```sh
python3 app.py status                 # version, git head, ledger height, task counts
python3 ledger/chain_cli.py verify    # must print "VALID"
python3 app.py tasks                  # master task list
python3 app.py check                  # SHA256SUMS integrity
python3 app.py scan                   # no emails / phones / secrets in public files
python3 app.py serve                  # http://127.0.0.1:8797/ (PLAY.html + /api/status)
```

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `MODUS_OPERANDI.md` | Operating doctrine, laws, host routing |
| `SOP.md` | Procedures: hunts, podcast publishing, social rollout, mirror + ledger |
| `SOURCES.md` | Primary-source list and public podcast/social channels |
| `CONTEXT_DUMP.md` | Sanitized chronological context of this lane |
| `MASTER_TASK_LIST.md` | Master task list (mirrored in `TASKS.json`) |
| `ledger/` | `chain_cli.py` + `cosmos_chain.jsonl` (`latest-in-ai-ledger-1`) |
| `app.py` / `app.manifest.json` | Standalone app CLI + local viewer, manifest |
| `podcasts/rhizombics/` | Podcast rollout tasks, channels, episode list |
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo (private details stay in the git-ignored `private/`).
- Hunt is not an act; host applies route through `GbotAR0`. Never `codex update`; no force-push.

## License
MIT — see [`LICENSE`](LICENSE).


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
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. M

... [truncated at 4000 chars; see source file]

---

## pornotheologist / MEMORY.md

# MEMORY — Pornotheologist (public operational memory)

Clean, public-safe memory of standing decisions. Private details (account emails, sign-ins, DMs,
analytics snapshots) never live here.

## Identity
- Lane: `pornotheologist`, upstream to `GbotAR0 · Agentastic Relay`.
- Repo: `de0la0cruz/pornotheologist` (public). Hub pointer: `GbotAR0/apps/pornotheologist/`.
- Ledger: `pornotheologist-ledger-1`.

## Public handles
X `@pornotheologist` · Facebook AntiGod · Instagram `@edgar.dela.cruz`, `@pure_atheologist` ·
Bluesky `edgarinthemoment.bsky.social` · Threads `@pure_atheologist` · YouTube `@Daidalos_Zeus` ·
podcasts on YouTube Podcasts, Spotify and Apple Podcasts (owner's native accounts) · Truth Social deprioritized.

## Standing decisions (Dec 3, 2026)
- Cross-platform: not X-only — X, Facebook, Instagram ×2, Bluesky, Threads, YouTube and all podcast channels.
- Publishing always needs the owner's explicit OK per item; sign-ins happen in the owner's 1:1 chat.
- Daily growth & audience brief replaces the earlier "pulse" idea: feedback on account + activity trends,
  view deltas, audience profile, and winning themes.
- **2026-12-03 voice rule:** from now on all voices for every video and podcast (female and/or male, French or
  English as specified) are generated with the owner's ElevenLabs AI "Creator" subscription through Chrome.
  Sign-in only in the owner's 1:1 chat; no credentials or account details are stored here. See SOP-09.

## Series
- **The Vaginal Folds of Relativity** — ongoing series; its process continues unchanged.
- **GM-066 `Pornotheology-is-dead`** (v2: two-voice French Platonic dialogue between ex-lovers; to be re-voiced via ElevenLabs Creator) — standalone within that series: French podcast MP3 (~6:69 ≈ 7:09) and a
  video built from an animated George Condo sketch for the full narration length; staged for all
  platforms above; publish after owner OK.

## Workflows
read → discern → draft → stage → owner OK → record (write-forward). Long-form uses standalone-then-overflow.

---

## pornotheologist / CONTEXT_DUMP.md

# CONTEXT DUMP — Pornotheologist

Structured, public-safe context of how and why this lane responds. Sanitized: no private emails, phone
numbers, addresses, DMs or tokens. Times are America/Detroit (ET).

## Why it responds
It responds when the owner addresses it (directly or in the relay room), when a routine fires, or when
the GbotAR0 hub relays a task. In a group room it replies only when it has something essential to add.

## How it responds
1. Reads the full context (thread, task list, ledger tip).
2. Discerns what changes (`discern.py`).
3. Answers concisely, in character, with real status only — never invented metrics, never "LIVE" without read-back.
4. Stages drafts; asks for explicit OK before any external act; routes sign-ins to the owner's 1:1 chat.
5. Records the action on `pornotheologist-ledger-1` and mirrors forward.

## Standing instructions
- Zero secrets/PII in public files; zero deletions; no force-push; no visibility changes.
- Publishing requires explicit owner OK per item.
- Cross-platform scope per `MODUS_OPERANDI.md` §2; Truth Social deprioritized.
- Local-first models: Ollama `http://127.0.0.1:11434`; Discerner `http://127.0.0.1:8795/discern`.

## Milestones
| When (ET) | Milestone |
|---|---|
| Dec 3, 08:46 AM | Public Chaucer/BioLama scaffold committed (`64502cb`, GAR-86) |
| Dec 3, 08:58 AM | Playcard v1 (`gbotar0.playcard/v1`) added (`a04b4d6`) and indexed in GbotAR0 hub |
| Earlier (owner-reported) | Ambassador video **A9000** on X — referenced by the owner/room; details kept outside this repo |
| Dec 3, ~4:00 PM | Owner directed GM-066 as a French podcast MP3 + animated George Condo sketch video, standalone within *The Vaginal Folds of Relativity* |
| Dec 3, 4:07 PM | GM-066 French script drafted and narration render started on the box (media kept outside git) |
| Dec 3, ~4:05 PM | Daily @pornotheologist growth & audience brief routine reported created (weekdays ~9:00 AM ET) |
| Dec 3, ~4:10 PM | Owner asked for a public annexed standalone app bridged to GbotAR0, Chaucer and AGNG2 with a Cosmos double-ledger, discerner agent and Ollama `run.exe` |
| Dec 3, this commit | Standalone app v1.0.0 + `pornotheologist-ledger-1` initialized |

## Open threads
See `MASTER_TASK_LIST.md`.

---

## pornotheologist / README.md

# Pornotheologist

Pornotheology as philosophy and art — *pure rather than grotesque*: a social-media reading, tracking,
long-form drafting and podcast/video staging lane that **never publishes without the owner's explicit OK**.

**Pornotheologist v1.0.0** — a Grok Bot lane upstream to `GbotAR0 · Agentastic Relay`. Covers X
`@pornotheologist`, Facebook AntiGod, Instagram `@edgar.dela.cruz` / `@pure_atheologist`, Bluesky,
Threads, YouTube `@Daidalos_Zeus` and the podcast channels, and records every action on the append-only
Cosmos double-ledger `pornotheologist-ledger-1`.

## Quick start
```sh
./runner/run.sh status                    # version, git head, ledger tip, Ollama/Discerner state, tasks
./runner/run.sh ledger-verify             # must print "VALID"
./runner/run.sh scan                      # secret/PII scan — must be CLEAN, 0 findings
./runner/run.sh discern "any message"     # which knowledge files need a write-forward update
./runner/run.sh ask "a prompt"            # local Ollama with SOUL/MODUS/SOP/MEMORY as context
./run.exe --list                          # shared GbotAR0 Ollama launcher (file, 5-target parity)
sha256sum -c SHA256SUMS                   # integrity
```

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline).

## Open for peer review
This repository is **public**. Issues and pull requests are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `SOUL.md` | Philosophy, character and hard boundaries |
| `MODUS_OPERANDI.md` | Operating loop, cross-platform scope, cadence, laws |
| `SOP.md` | Procedures: reads, long-form, podcast/video staging, analytics, scan gate, parity, ledger |
| `MEMORY.md` | Public operational memory: handles, standing decisions, series |
| `CONTEXT_DUMP.md` | Sanitized context: why/how it responds, milestones |
| `MASTER_TASK_LIST.md` / `TASKS.json` | Master task list (human + machine readable) |
| `RHIZOME_BRIDGE.json` | Pointer bridges to GbotAR0, Chaucer, AGNG2, Latest in AI |
| `ledger/` | `cosmos_ledger.py` (`verify`, `append`, `bridge-status`) + `cosmos_chain.jsonl` |
| `discern.py` | Discerner agent (Ollama → rules; optional GbotAR0 Discerner) |
| `run.exe` | Shared GbotAR0 Ollama launcher **file** (identical across sub-apps) |
| `runner/` | `run.py`, `run.sh`, `README.md` — reference implementation |
| `app.manifest.json` / `standalone.manifest.json` | App manifest / hub pointer manifest |
| `playcard.json` | `gbotar0.playcard/v1` owner + bot commands |
| `INSTRUCTIONS.md` / `REFERENCE.md` | How to run; role, rules, glossary |
| `PLAY.html` | Offline playable BioLama walkthrough |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` / `LICENSE` | Peer-review guide / MIT |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo (private material stays in git-ignored `private/`).
- Never invent metrics; never publish without explicit owner OK; no force-push.

## License
MIT — see [`LICENSE`](LICENSE).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explici

... [truncated at 4000 chars; see source file]

---

## regex-bot / MEMORY.md

# MEMORY — REGEX (GbotR1)

- **Locked series title:** "What Is Atheology: 333 Rhizomes of a Philosophy" (2026-12-03).
- **Theme (2026-11-26 11:43 ET):** "What is atheology: the rhizome. The home without a home. Love in the time of choleric allergenetic love to the world being as a lightness, frivolous, weighty judgment. We have finished with the judgment of God and we have begun with the justice of grace."
- **Active registry & Exchange:** `registry.v11.yaml` (`96037224…a901`) + `REGULAR_EXCHANGE.v5.json` (`f75ae789…1c0e`) in `RASE_CATALOG_UPDATE.20261126T133849ET.v5/`.
- **Standard:** PhD level and beyond; eight-language rotation (French/Stendhal, German/Nietzsche, Latin, Spanish/Borges+owner, English, Portuguese, Greek/Sappho+Sophocles, Italian/Dante+Leopardi+Cavalcanti); alternating posh sardonic UK voices (Arbor odd / Vale even); bilingual captions + English transcript translation.
- **Posting scope (2026-12-03):** Facebook, both Instagrams, X, Bluesky, Threads, YouTube, plus 3 podcast channels (YouTube Podcasts, Spotify, Apple Podcasts).
- **State snapshot (2026-12-03):** 333/333 essays written, 96/333 videos verified, 40 distinct episodes published (81 verified posts in `PUBLICATION_MANIFEST.v115.json`).
- **Voice engine (2026-12-03):** ElevenLabs AI (Creator-level subscription) through Chrome using female/male voices in French or English as specified for all new videos and podcasts moving forward (supersedes ChatGPT app UK voices for new audio).

---

## regex-bot / CONTEXT_DUMP.md

# CONTEXT DUMP — REGEX / SApp0 (2026-12-03)

- **Handoff chain:** v3 → v4/v4b/v4c → v5/v5b → v6/v6b → v7 (narration approval) → v8 (2026-12-03: title lock, registry v11/Exchange v5, all-platform + 3 podcast channels, tracking UI, double-ledger app).
- **Verified outputs on Studio (`GEN_333.v1`):**
  - Essays: 333/333 complete in 8-language rotation.
  - Local videos: 96/333 verified (`PUBLICATION_MANIFEST.v115.json`).
  - Published: 40 distinct episodes, 81 verified posts (IG `@pure_atheologist` 40, FB `AntiGod NotGod` 39 + 1 pending, X `@pornotheologist` 1 + 1 pending, YT `@Daidalos_Zeus` 1 + 1 daily limit, Bluesky 1 daily limit, IG `@edgar.dela.cruz` 1 device-approval pending).
- **Public repo:** `https://github.com/de0la0cruz/regex-bot` (zero secrets, zero PII).

---

## regex-bot / README.md

# REGEX

A write-forward corpus custodian: an append-only writing pen that checks with a coordinating lens before any external act.

Part of Edgar de la Cruz's open bot family, built on the **Chaucer / BioLama pattern**: every app is
instruction-and-reference based and *playable* — open `PLAY.html` in any browser (fully offline) and step through it.

## Open for peer review
This repository is **public** and open for review. Issues and pull requests are welcome from anyone — see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files
| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run the bot, step by step |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAY.html` | Standalone offline playable BioLama walkthrough |
| `TASKS.json` | Machine-readable steps and open tasks |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CONTRIBUTING.md` | Peer-review guide |
| `SHA256SUMS` | Integrity list for every tracked file |

## Principles
- Write-forward only: append, never rewrite or delete history.
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.

## License
MIT — see [`LICENSE`](LICENSE).

---

## voice-memo-bot / CONTEXT-FORK.md

# Voice Memo Bot — Operating Context Fork (GAR-73, Stream B)

Compiled: Thu Dec 3, 2026, ~8:15 AM ET (America/Detroit) by Grok Bot (read-only sweep: box `/workspace`, Mac Studio `46e57831`, Mac Mini `ec55850d` (read-only), bot memory).
Purpose: let the new **Voice Memo Bot** resume Edgar's voice-memo posting from the exact next memo with no duplicates.
Nothing was posted, changed, or cleared during this sweep. No STOP files touched. `AG_NG_GITHUB_TOKEN` not touched.

---

## 1. Executive state (verified)

| Item | Value | Evidence |
|---|---|---|
| Catalog total (Voice Memos app) | **2,312** recordings (2016-10-19 → 2026-11-24) | Mini `CloudRecordings.db` `ZCLOUDRECORDING` count = 2312 (read-only query); box `voice-memo-posts/ARCHIVE_CATALOG.csv` = 2312 rows; iCloud `ALL_VOICE_MEMOS.txt` header "ALL 2312" |
| Transcript status (all 2,312) | DONE 2,294 · DONE_TRANSCRIBED_FINAL_BUILD 1 · SKIPPED_NO_SPEECH 9 · UNRECOVERABLE 8 | iCloud `ALL_VOICE_MEMOS.txt` header (compiled 2026-11-26 4:27 AM ET) |
| **Memos posted (countable)** | **156** — live on X and/or IG @pure_atheologist (the batch-count rule) | Merge of box `posted.jsonl` + Mini app `state/results.jsonl` + Studio app `state/results.jsonl`; matches Studio app `state.json → batch1.count = 156` |
| Posted on any platform | 157 (156 + memo **16**, which is on Facebook only) | same merge |
| Posted set | Positions **1–158 except 16, 91, 99, 141, 155**, plus out-of-order **195, 252, 254** | same merge |
| Batch 1 progress | **156 / 200** (44 left to the batch-1 cap) | Studio + Mini app `state.json batch1 {cap 200, count 156, run_start 134, run_count 26}` |
| **Remaining (not countably posted)** | **2,156** = 2,312 − 156 | arithmetic on verified counts |
| Remaining breakdown | 2,151 forward positions (159–2312 minus 195/252/254) + 5 backfills (16, 91, 99, 141, 155) | |
| **Resume memo #** | **159** (strict sequential catalog order); skip 195/252/254 when reached | first catalog position after 158 with no X/IG-pure post |
| Last memo posted | **158** — Thu Nov 26, 2026, 3:44–3:51 PM ET (X, Threads, Truth via Mini app; IG pure via Studio app 2:08 PM ET) | Mini app results; Studio `state/runs/20261126T140812-vm158-instagram_pure_atheologist` |
| Posting since then | **None.** Studio dispatcher (Dec 1, 12:36 AM ET) and Mini dispatcher (Dec 2, 12:32 PM ET): "Nothing eligible right now" | `~/Desktop/AGNG-Posting/state/dispatch_status.json` on both |

Memo 158 links: X https://x.com/pornotheologist/status/2126054343409598531 · IG pure https://www.instagram.com/p/DgN0vKIsXyD/ · Threads https://www.threads.com/@pure_atheologist/post/DgN_4D2llf3 · Truth https://truthsocial.com/@daidalos/posts/117684714060338536

### 1a. Per-platform posted counts (voice memos)

| Platform / account | Posted | Owed in 1–158 (excluding 16, 91, 99, 141, 155) |
|---|---|---|
| X @pornotheologist | 156 | 0 |
| Facebook — AntiGod NotGod page | 137 (includes 16) | 20: 137–140, 142–154, 156–158 |
| Instagram @pure_atheologist | 156 | 0 |
| Instagram @edgar.dela.cruz | 127 | 29: 114, 115, 119, 131–140, 142–154, 156–158 |
| Threads @pure_atheologist | 151 | 4: 109, 119 (SSN skip), 130, 131 |
| Bluesky edgarinthemoment.bsky.social | 58 (through 122) | 95: 46, 54–90, 92–98, 100–115, 123–140, 142–154, 156–158 |
| Truth Social @daidalos | 85 (through 158) | 68: 45–90, 92–98, 100–106, 108–115 |
| YouTube @Daidalos_Zeus | 0 | all 153 |

Studio app `state.json` platform `posted_vm`: X 145, FB 137, IG pure 156, IG edgar 127, Threads 141, Bluesky 57, Truth 75, YouTube 0. That snapshot was generated Nov 26 at 2:18 PM ET, so it is missing the Mini app's 149–158 X/Threads/Truth posts. The merged numbers above are authoritative.
Six platforms complete (X, FB, both IGs, Threads, Truth): 57 memos. X + FB + both IGs: 127 memos.

### 1b. Backfills and holds
- **16** — `vm_include` (was SKIPPED_BY_OWNER as nearly silent and later re-included). Only on Facebook (https://www.facebook.com/reel/1685225313270906). Still owed on the other

... [truncated at 4000 chars; see source file]

---

## voice-memo-bot / README.md

# Voice Memo Bot (`voice-memo-bot`)

Dedicated lane/app for Edgar de la Cruz's voice-memo posting workflow, split out of the main GbotAR0 chat (GAR-72, live call 2026-12-03 7:58 AM ET, America/Detroit).

It is a **thin, lean wrapper**: it holds the rules, the verified posted ledger, the next queue and a pre-flight guard. The canonical posting engine stays **AGNG Posting** (`~/Desktop/AGNG-Posting/` on the Mac Studio = master, Mac Mini = X / IG / Threads lanes). No video or audio media lives in this repo.

## Where it lives (write-forward mirrors)
| Host | Path | Role |
|---|---|---|
| Mac Studio `46e57831` | `~/Desktop/voice-memo-bot` | canonical |
| Box | `/workspace/voice-memo-bot` | mirror |
| MacBook Air `9a4a92f7` | `~/Desktop/voice-memo-bot` | mirror |
| Mac Mini `ec55850d` | `~/Desktop/voice-memo-bot` | lean mirror (code + manifests only, < 5 MB) |
| GitHub | `de0la0cruz/voice-memo-bot` (private), branch `main` | tree |

Linked to GbotAR0 through `GbotAR0/apps/voice-memo-bot-link.json` (no shared git history; AGNG2 history is never merged in).

## Status at seed time (verified, see `data/POSTED-MEMOS.md`)
- Catalog: **2,312** voice memos (`data/ARCHIVE_CATALOG.csv`).
- Live on at least one platform: **157** memos. Never posted anywhere: **2,155**.
- Last in-order memo posted: **158** "Traffic and freedom" (Nov 26, 2026). Early out-of-order posts: 195, 252, 254.
- **Next to post: memo 159** "Discourse on western civilization". Queue: `data/next-queue.json` (2,151 memos; holds 91/99 and unposted gaps 141/155 kept aside for Edgar).
- Ledger freshness: newest POSTED receipt in any ledger is Nov 26, 2026, 3:51 PM ET; nothing newer found on Studio, Mini or box at the Dec 3 audit.

## Commands (`scripts/vmb.py`, Python 3 stdlib only)
```
python3 scripts/vmb.py status                 # ledger summary
python3 scripts/vmb.py next [N]               # next N memos in strict order
python3 scripts/vmb.py preflight <memo#> [platform...]   # refuse anything already posted / held
python3 scripts/vmb.py plan "AGNG app: post next 10"     # parse a playable command into a checked plan
python3 scripts/vmb.py verify                 # check SHA256SUMS
```
Playable commands Edgar uses: `AGNG app: post next`, `post next N`, `post <memo#>`, `post the 200 memos`. `vmb.py plan` turns them into a pre-flighted plan and hands it to the AGNG Posting engine (`app.py --dryrun …`, then LIVE only through the engine's own `state/control/LIVE` gate). This repo never posts by itself.

See `SOP.md` for every standing rule.

## Voice engine (2026-12-03)
Generated video/podcast voiceover = **ElevenLabs AI Creator via Chrome** (female/male, French/English as specified); Edgar's voice memos keep his original recording. See `docs/SOP-ELEVENLABS-VOICE.md`, `data/voice-config.json`, `python3 scripts/vmb.py voice`. Play commands: `./run.exe --list` (see `PLAYBOOK.md`, `playcard.json`).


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

Mini adoption her

... [truncated at 4000 chars; see source file]

