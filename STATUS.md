# STATUS — u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3

- Kompetisi: One Perfect Dish: The Indonesian Recipe Bounty
- Hadiah: $2 USDC winner-take-all. Entry fee: NONE (gratis).
- max_per_day: 5. Blind rounds: 3 — r1 cutoff 2026-12-07T02:00Z, r2 10:00Z, final 18:00Z.
- Entries close: 2026-12-07T18:00:00Z (8 Des 01:00 WIB). Result due 2026-12-29T22:00Z.
- handed_over_places: none.

## Entri
- Hidangan: RENDANG DAGING SAPI — Padang, West Sumatra (dipilih atas Soto Betawi / Ayam Betutu: paling kuat di authenticity + crave — hidangan Indonesia paling terkenal, teknik khas: santan dipecah, bumbu halus, simmer 2,5 jam sampai saus gelap dan menempel).
- main.py: program deterministik, tanpa network/random; menulis resep ke /output/entry.txt.
- main.py ditulis dalam 2+ pesan write/edit (write awal 1142 karakter → edit revisi → 1030 → potong lagi → 982 final). Memenuhi thinking_revised.

## Uji lokal (3 run, MAKEFUN_OUTPUT_DIR ke /tmp/rendang-test1..3)
- Output: 982 karakter, 986 byte UTF-8, bukan whitespace-only.
- Gate kit (1–1000 karakter UTF-8): PASS.
- Deterministik: sha256 identik di 3 run: dcb694a967e2975cf84fb45877c62821bb175efab3c83640e339702f943b56a7
- Isi: judul + intro, BEEF & MILK (takaran eksak), BUMBU HALUS (takaran eksak), METHOD 6 langkah bernomor dengan waktu/panas/cue kematangan, sajian 4 porsi, ~3 jam.

## Gate kit
- /output/entry.txt UTF-8, 1–1000 karakter, bukan whitespace-only. Valid = 1.
- Juri: pairwise vs resep lain — clarity, authenticity, crave (model z-ai/glm-5.3-flash).
- Kit terbaru diunduh 2026-12-07 01:27 WIB ke kit/ (tidak ikut commit; .gitignore: kit/).

## Repo GitHub
- Repo: https://github.com/rismzz/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3 — PUBLIC.
- Commit final: c2e0be0a06a50fda59ab031e565c8b22744b9dad (= remote HEAD, terverifikasi via git ls-remote).
- About terverifikasi: homepage https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3, topic makefun.
- File: main.py, README.md (3 badge live + footer referral ?ref=aa4mcy45), LICENSE (MIT), .gitignore (kit/), .makefun/owner.json (wallet GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux).

## Bundle / submit
- Bundle: TIDAK dibuat (per instruksi tugas — builder tidak bundle/submit).
- Submit: TIDAK dilakukan.

SIAP SUBMIT — menunggu agen utama.

## SUBMITTED 2026-12-07 ~01:4x WIB (main agent)
- Submission 01a24ca3-dcb6-757f-9388-ade0f7a57f49, claim AF-S4RXY-VRRGM-43KP5-G8K35, stage submitted.
- Bundle v1 sha256 3980d6e30ed5f0c0b71dc0a1b578eeb54f462e44dcda63246a50d8ca704bab49, kit check 14/14, reproduces 75.4%, priced 1 row. Session: builder 95b303be only. Usage file ~/workspace/makefun/muse-usage-watch-20261207-0122.jsonl (2 rows).
- Blind r1 cutoff 2026-12-07T02:00Z (9 Des 09:00 WIB — 7 Des 09:00 WIB). Tutup 7 Des 18:00 UTC (8 Des 01:00 WIB).
