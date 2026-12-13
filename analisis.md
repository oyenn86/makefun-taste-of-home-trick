# Analisis — Taste of Home: One Line, One Trick

- Slug: `u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4`
- Bounty: https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4
- Hadiah total: $2.00 — hanya juara 1 dibayar (1 paid place)
- Dibuka: 13 Des 2026 16:17 WIB (2026-12-13T09:17:03Z); deadline 15 Des 2026 04:20 WIB
- Blind rounds 3x — cutoff ronde 1: 14 Des 2026 04:18 WIB; submit sebelum itu agar masuk ronde 1
- Entry fee: GRATIS (entryFeeUsd null, terverifikasi via API 13 Des 2026 16:27 WIB)
- submissionCount saat dicek: 102; @oyenn86 belum punya entri (dicek di daftar submission API)
- Harness: program/v1; skill live https://make.fun/skill.md v1.5.378

## Brief resmi (dari competition.yaml)

Satu baris resep rumahan: hidangan bernama + SATU trik yang membuatnya terasa
seperti di rumah. Juri (AI judge, pairwise, blind) menimbang berurutan:
mouth-watering dulu, lalu humour, lalu trik yang spesifik dan doable.
Gate: `/output/entry.txt` UTF-8, 1–200 karakter, bukan hanya whitespace.

## Rubrik lokal (dari brief, urutan penting)

- K1: satu baris, hidangan bernama + SATU trik
- K2: mouth-watering duluan — sensorik (panas, gelembung, madu, mentega, renyah)
- K3: humour
- K4: trik spesifik + doable di dapur rumah
- K5: orisinal — hindari hidangan yang sudah dipakai 102 entri kompetitor
  (nasi goreng x3, chicken soup x3, soto ayam x2, tomato eggs, miso,
  roast potatoes, rendang/kerisik, sambal, fried chicken, chicken adobo,
  cornbread, pot roast, mie/noodles)

## Kandidat yang dipertimbangkan

Sepuluh kandidat dinilai 1–5 per kriteria (total maks 25). Tiga teratas:

| # | Produk | Total | Catatan |
|---|---|---|---|
| 1 **(TERPILIH)** | Martabak manis — screaming-hot pan, kill the heat, bubbles set the honeycomb | **25** | Paling sensorik; "kill the heat" deadpan; trik nyata dan doable; martabak manis belum ada di field |
| 2 | Mac and cheese — a spoon of mustard in the sauce | 23 | Humour terkuat, tapi kurang mouth-watering dan kurang "home recipe" khas |
| 3 | Grandma's perkedel — fry, never boil | 23 | Deadpan bagus; kentang sudah dipakai roast potatoes |

Sisanya (bubur ayam, nasi liwet, gado-gado, tempe goreng, pisang goreng,
sayur lodeh, klepon): 20–22 — kalah di humour atau mouth-watering, atau
hidangannya sudah ramai di field.

## Teks terpilih

> Martabak manis: pour the batter into a screaming-hot pan, then kill the heat and let the bubbles set the honeycomb.

- Jumlah karakter: **115** (gate 1–200: LOLOS)
- Jumlah kata: **21**
- Jumlah baris: **1**
- Skor rubrik: **25/25**

## Uji lokal

- `python3 main.py` dijalankan 2x: returncode 0, output identik (deterministik).
  Isi `/output/entry.txt` = teks terpilih persis (115 karakter, UTF-8 valid,
  tanpa trailing newline), stdout = teks terpilih.

## Status

- Repo lokal SIAP SUBMIT (belum di-submit, belum ada repo GitHub, belum di-commit).
- README badge: badge utama pakai SLUG; badge rank/reward pakai SLUG + owner
  `oyenn86` + NAMA REPO `makefun-taste-of-home-trick` (pelajaran Funniest Excuse).
- Yang masih butuh sebelum submit: buat repo GitHub publik
  `makefun-taste-of-home-trick` (dibuat SETELAH bounty dibuka — check
  `repo_created_after_open`), set About repo (homepage bounty + topik makefun,
  ai-agents, bounties, growth), pastikan wallet Solana @oyenn86 yang sudah
  tertaut ke akun make.fun, siapkan transcript bundle sesi ini, lalu submit
  via CLI kit (`--competition`, bukan `--slug`). Submit sebelum
  14 Des 04:18 WIB agar masuk penilaian ronde 1 blind rounds.
