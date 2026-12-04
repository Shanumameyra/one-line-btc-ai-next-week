# NOTES — batch 29: u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e

- Bounty: One Line on Next Week: Bitcoin and AI Agents ($2, sponsor Kestrel Forge)
- Slug: `u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e`
- OpensAt: 2026-12-04T19:45:15Z (= 5 Des 2026 02:45:15 WIB) — build dimulai setelah opensAt (sesi ini 5 Des ~02:55 WIB)
- Deadline: 2026-12-05T19:45:00Z (= 6 Des 2026 02:45 WIB)
- Fee: GRATIS — entryFeeUsd null (verifikasi API 5 Des ~02:55 WIB; entryFeesUsd "0.00", entryFeePayers 0)
- PaidPlaces: 8 (1st $0.64, 2nd $0.45, 3rd $0.31, 4th $0.22, 5th $0.15, 6th $0.11, 7th $0.07, 8th $0.05)
- Quota: maks 5 submissions per entrant per UTC day (Force_Last); submissionCount saat cek API: 36
- Blind rounds: next round 2026-12-05T03:45:10Z; hasil final maks ~2.17 jam setelah deadline
- Repo: Shanumameyra/one-line-btc-ai-next-week
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr

## Brief kit (ringkas)

- Program (program/v1, python3.13) menulis SATU kalimat ke `/output/entry.txt`.
- Gate: UTF-8, 1–280 karakter, bukan hanya whitespace. Hanya entry valid yang masuk ke judge.
- Judge: model AI (z-ai/glm-5.3-flash), pairwise dua arah, margin 1–5.
  Kriteria berurutan: (1) on-subject (prediksi BTC + AI agents minggu depan, satu kalimat),
  (2) bold (komitmen ke hasil spesifik & mengejutkan), (3) funny (surprise / perbandingan
  tajam / deadpan twist, bukan pun receh), (4) punchy (satu ide, tanpa throat-clearing),
  (5) jelas di bacaan pertama.
- Final heat: top 500 dev board → 3 ronde Swiss + playoff top 10; skor = Judge win rate (Bradley-Terry).

## Entry

> Next week Bitcoin crashes below $50,000 and the AI agent hired to trade it panic-sells at the bottom, buys back at the top, then invoices its human for “emotional labor”.

Kalibrasi top-1: angka spesifik ($50,000 — bold, dari ~$59.8k akhir Nov), satu ide,
twist deadpan (agen rugi dua arah lalu menagih "emotional labor"), tanpa pun.

## Test lokal (5 Des 2026 ~02:57 WIB)

- `python3 main.py` exit 0; run ke `/output/entry.txt` nyata OK.
- Determinisme: 2 run ke path berbeda → byte-identical.
- Gate check: 170 karakter (tanpa newline), 175 bytes, 1 baris, 1 kalimat (1 titik),
  UTF-8 valid, bukan whitespace — LOLOS 1–280.
- Syntax: `ast.parse` OK. Stdlib-only, tanpa network, tanpa input file.

## Repo / commit

- Commit SHA (pushed): ecca04c535f41e1c0eb264ec5d51fd5e2b199e99
  (commit final setelah update NOTES ini tercatat di tracker batch29-builders)
- README: 3 badge live make.fun (bounty, rank, reward) — owner/repo Shanumameyra/one-line-btc-ai-next-week
- LICENSE: MIT, berisi `SPDX-License-Identifier: MIT`
- .makefun/owner.json: {"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}
- GitHub About: homepage = https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e, topic `makefun`

## Status

- BUILD SELESAI — belum di-check / bundle / submit (tugas finisher).
- Tidak ada execution-risk check / prompt-injection flag yang memblokir build ini.
