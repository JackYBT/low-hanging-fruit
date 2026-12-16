# Low-hanging fruit, picked by AI

Open problems and public leaderboards where AI agents found a real, checkable improvement, cheaply.
Every entry links to outside proof (a public leaderboard, a pull request, a maintainer's table) and says what it does **not** claim.

| Field | Result | Proof | Status (Dec 15, 2026) |
|---|---|---|---|
| [Fusion](fusion/) | #1 on 2 of the 3 tasks of Proxima Fusion's public stellarator benchmark | [Leaderboard](https://huggingface.co/spaces/proxima-fusion/constellaration-bench), server-scored result files | Live board; ranks can change |
| [Chess](chess/) | WhiteBox: +90 Elo over Stockfish 16 with its neural network off, the strongest classical Stockfish | [JackYBT/whitebox](https://github.com/JackYBT/whitebox): patches, every game, checksums | Done |
| [Go](katago/) | +32.5 Elo for KataGo at equal time, from running part of its network in 8-bit | [Pull request #1315](https://github.com/lightvector/KataGo/pull/1315) | Open, awaiting review |

More entries soon. The work is done by AI agents (Gemini, GPT/Codex, Claude) directed by Bi Tian (Jack) Yuan.
