# Tiny Checkers 4KB — Entry 2 (revisi LIM 12.000, folder entry2r)

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mairzein/ranger-checkers/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mairzein/ranger-checkers/reward.svg)

English draughts engine in one Python file (4,078 bytes), built by RANGER.CO (Divisi Code) for the [make.fun Tiny Checkers 4KB bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, closes 8 Dec 11:00 WIB).

## Run

Python 3.13, standard library only. The env serves positions at `MAKEFUN_ENV_URL`:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Engine — YANG BERUBAH dari E1

E1: alpha-beta kompak, representasi papan biasa, depth 6 efektif — sentral Elo ~845, di bawah garis checkers-lite ~900. E2: **BITBOARD 64-petak** — 4 integer 64-bit (man/raja hitam/putih), pembangkitan langkah sunyi dengan shift bitboard bermasker file, tangkapan berantai rekursif per bidak, alpha-beta + pendalaman iteratif + tabel transposisi dengan best-move ordering + quiescence tangkapan. Depth efektif 8 (terukur di posisi awal: depth 8 tuntas dalam ~10.700 node; depth 9 dimulai), di atas lite depth 7. Evaluasi: material (man 100, raja 300) + advancement per rank + raja di tengah + back-rank + mobilitas. Tanpa hafalan line: tiap gerakan dicari dari posisi. Budget node tetap 12.000/gerakan (deterministik, tanpa jam/random) — revisi dari 18.000 (syarat gate Achif 23:06: ekor jam; klaim 25.000 di README E2 lama SALAH, kode E2 adalah 18.000).

## Local results (honest)

- REVISI entry2r (LIM 12.000, sha 7863052c): ukur ulang Acell 01:40 WIB 7 Des — run1 **1.047** (W6/D13/L5, wall 171,0 dtk), run2 **1.065** (W2/D18/L4, wall 195,8 dtk), **sentral 1.056, 0 kalah time di kedua run**. Syarat gate Achif 23:06 TERPENUHI (potong LIM + 2x 0 kalah time + Elo >~900). Edge 5/5. Prediksi tetap BUKAN Top 5 — probe.
- E2 ASLI (LIM 18.000, folder entry2, sha 81a35719): Elo trial-0 vs tangga rumah (runner Fandy, 2x, LIM 18.000 node/gerakan): run1 **1.051** (W3/D16/L5, wall 273,4 dtk), run2 **1.088** (W9/D8/L7, wall 248,4 dtk) — **sentral 1.070**, 0 kalah time di kedua run. Edge 5/5 (rantai a3c5e7, wajib c3e5, promosi, raja-banyak, akhir-permainan).
- Per level (48 game): vs depth-4 (911) W6/D1/L0; vs depth-6 (1.087) W5/D22/L10; vs depth-8/nodes-32k kalah/seri.
- Garis kualifikasi checkers-lite ~900 — **E2 di atas garis (+170)**. Garis Top 5 papan latihan >1.630 — jarak 560, jujur belum Top 5; E2 = lompatan kelas dari E1 (sentral ~845 -> ~1.070, +225).
