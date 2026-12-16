# Chess

## WhiteBox: the strongest classical (no neural network) Stockfish

Since 2020, Stockfish evaluates positions with a neural network (NNUE), and its hand-written "classical" evaluation was left behind.
AI agents went back to it: **WhiteBox 2** replaces Stockfish 16's hand-written evaluation with fitted tables distilled from Stockfish 19's
network, and **WhiteBox 2-CH** adds one search idea ported from Stockfish 19 (correction history). No neural network runs at play time.

| WhiteBox 2-CH vs Stockfish 16 classical (`Use NNUE=false`) | Games | Elo, 95% interval | Result |
|---|---:|---:|---|
| 10+0.1, SPRT [0, 2] | 1,600 | +86.4 ± 11.4 | passed |
| 60+0.6, SPRT [0.5, 2.5] | 1,476 | +90.2 ± 10.5 | passed |

WhiteBox 2 also beats every official Stockfish release from 11 to 14 with its neural network off, by +98 to +120 Elo (1,000 games each).
Patches, build scripts, every game (PGN) and checksums: **[JackYBT/whitebox](https://github.com/JackYBT/whitebox)**.

What we do not claim: it is not stronger than any engine that uses a neural network, and its evaluation tables were distilled from one.

## In progress: a new Stockfish network

Agents fine-tuned the current official Stockfish network with no code changes. On Stockfish's own distributed test server it
[passed the short time control](https://tests.stockfishchess.org/tests/view/6b2034fde9b7fc41a975060a) (+2.09 Elo, 54,656 games).
The [long time control test](https://tests.stockfishchess.org/tests/view/6b20e8dc01de54bfcf119945) is running and is currently about
even, so this is **not** a confirmed improvement yet. We will record the result here either way.
