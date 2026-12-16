# Go: a faster KataGo

[KataGo](https://github.com/lightvector/KataGo) is the strongest open-source Go engine.
[Pull request #1315](https://github.com/lightvector/KataGo/pull/1315) adds an opt-in option (`cudaUseInt8`, off by default) that runs the
three big matrix multiplies of each transformer block in 8-bit instead of 16-bit, with a Hadamard rotation (a trick from 8-bit LLM inference)
to keep the error small. It works on the unmodified official weights.

| Test (NVIDIA L4, `kata1-tf3-b11c768-s12382M`, vs KataGo master) | Games | Elo (95% CI) |
|---|---:|---:|
| Same time, 3 s per move | 1,200 | **+32.5 [+14.3, +50.9]**, p = 0.0005 |
| Same search, 800 visits per move | 2,400 | −10.1 [−23.7, +3.4], not significant |

It does not judge positions better. The network runs 9.5% faster, so KataGo searches 14% more per move in the same time.

## What we do not claim
- Measured on one GPU type (L4) and one network. The speed-up is smaller on an A100 (+6.8%), and INT8 was slower on a larger network.
- Short time control only so far; a 10 s per move match is running.
- The pull request is open and has not been reviewed yet.
