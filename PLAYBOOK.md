# Playbook — context-memory-bridge

1. Run `./run.exe --refresh` on any host to harvest live MO, SOPs, Master Task List, operating model, fleet inventory, and bot context.
2. Run `./run.exe --scan` (must report `0 findings`).
3. Run `./run.exe --verify` (must report `LEDGER VALID`).
4. Any bot in any 1:1 or group chat can read `dumps/INDEX.json` locally or from `https://raw.githubusercontent.com/de0la0cruz/context-memory-bridge/main/dumps/INDEX.json`.
