# Fusion: Proxima Fusion's ConStellaration benchmark

[ConStellaration](https://arxiv.org/abs/2506.19583) (NeurIPS 2025) is Proxima Fusion's public benchmark for designing stellarator plasma
shapes. Anyone can submit a shape; the benchmark's own server scores it with the same physics code for everyone.

| Task | Our score | Rank (Dec 15, 2026) | Designed by | Cloud compute | Server result |
|---|---|---|---|---|---|
| 1 · Geometric (roundness under constraints) | 0.98765 (max elongation 1.1112) | #1 of 45 entrants | Gemini 4 Neon agents | none | [result file](https://huggingface.co/datasets/proxima-fusion/constellaration-bench-results/blob/main/geometrical/2026-12-15T18-28-42.077507_geometrical_results.json) |
| 2 · Simple to build (coil-simplicity proxy) | 0.70553 (L = 14.1107) | #1 of 30 entrants | GPT-6.2 / 6.3 Astra (Codex) agents | about $3 | [result file](https://huggingface.co/datasets/proxima-fusion/constellaration-bench-results/blob/main/simple_to_build/2026-12-16T00-56-36.816541_simple_to_build_results.json) |
| 3 · MHD-stable (hardest) | 234.64 (hypervolume of 72 shapes) | #9 of 18 entrants | Claude Opus 5.5 and GPT-6.2 / 6.3 Astra (Codex) agents | about $16 | [result file](https://huggingface.co/datasets/proxima-fusion/constellaration-bench-results/blob/main/mhd_stable/2026-12-16T01-56-29.157288_mhd_stable_results.json) |

The exact submitted shapes are in [designs/](designs/), identical to the boundaries in the server's result files.

## Check it yourself
```
pip install constellaration==0.2.6   # the version the leaderboard scores with
python verify.py geometrical designs/task1_geometrical.json
python verify.py simple_to_build designs/task2_simple_to_build.json
```
Each run takes a few minutes (it solves the plasma equilibrium) and should reproduce the server's score.

## What we do not claim
- **Task 1 is scored on a polygon whose detail grows with the number of Fourier terms in the shape** (see the public audit,
  [proximafusion/constellaration#160](https://github.com/proximafusion/constellaration/issues/160)). Our shape uses more terms. On a smooth
  201-point measure, our shape's max elongation is 1.069, rounder than the previous #1 (1.094) but slightly less round than the current #2 (1.063).
- **Task 2's constraint violation is 0.0099**, inside the benchmark's 0.01 tolerance, like every top entry (0.008–0.0099).
  Our shape uses the standard resolution; it does not rely on tiny coefficients to raise it.
- **Tasks 1 and 2 did not start from another entrant's shape.** Task 1 started from scratch; Task 2 from shapes in published papers.
- **Task 3 started partly from the organizers' own baseline.** The Claude agents' 34 shapes descend from the 4-shape baseline that
  Proxima's team posted on the board in July 2025; the Codex agents' 38 shapes do not. Task 3 is scored on the combined set.
- The leads are small (0.002 and 0.008 in score). This is a benchmark of plasma shapes, not a reactor design, and not a fair
  model-vs-model contest: the agents worked different tasks with different budgets.
