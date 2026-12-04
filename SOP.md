# SOP — Context & Memory Bridge

1. **Single Shared Context Surface:** All bots and group chats share sanitized MO, SOPs, Master Task List, operating rules, and fleet state through `de0la0cruz/context-memory-bridge` and `GbotAR0/apps/context-memory-bridge/`.
2. **Write-Forward & Zero Deletions:** Never delete historical ledger blocks or force-push.
3. **Strict Privacy Gate:** Every refresh must pass `./run.exe --scan` with 0 secrets and 0 private-boundary findings prior to commit or GitHub push.
4. **Ollama Default:** Local queries route through `http://127.0.0.1:11434` via `./run.exe --ollama`.
5. **ElevenLabs Voice Standard:** Any video or podcast voice generated from bridge summaries uses ElevenLabs AI (Creator tier) via Chrome, female or male in French or English as specified.
