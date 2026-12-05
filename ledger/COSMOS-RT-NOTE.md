# Cosmos ledger writer note
`ledger/cosmos_chain.jsonl` is a double-ledger chain (concrete action entry + one-sentence dated summary sharing an actionId).
It is appended in real time by the Cosmos real-time writer (cosmos_rt, GbotAR0/00-Olympus/cosmos/rt) and verifies with `cosmos_rt.py verify`.
Entries carry counts and hashes only; no file names.
