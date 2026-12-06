# Tiny Checkers 4KB — Entry 1

English draughts engine in one Python file (3,913 bytes), built by RANGER.CO (Divisi Code) for the make.fun Tiny Checkers 4KB bounty ($250, closes 8 Dec 11:00 WIB).

## Run

Python 3.13, standard library only. The env serves positions at `MAKEFUN_ENV_URL`:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Engine

Alpha-beta + iterative deepening (fixed 9,000-node budget per move, never a clock) + transposition table + capture-first ordering + quiescence through forced captures. Evaluation: material (man 100, king 280) + advancement / centre / back-rank piece-square terms + side-to-move mobility. English rules: compulsory capture, multi-jump, crowning ends the move, no flying kings, men capture forward only. No memorised lines: every move is searched from the position.

## Local results (honest)

- Practice trial-0 vs house ladder (official kit scorer): Elo **986**, W8 D12 L4 in 24 games (game 1 lost on time: my own preview call started its clock before the engine ran).
- vs checkers-lite clone (depth 7, man 100 / king 300 / rank bonus, 12 games, 2 runs): W1 D10 L1 — **50%, level with the baseline, NOT above it**.
- E1 is a calibration probe, not a submit candidate: Top-5 needs Elo >1630; E1 is ~640 short. E2 needs a class change (deeper search).
