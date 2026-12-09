# NOTES — Describe Your Cat in One Line

Bounty: `u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`
Aturan: SATU baris, maks 200 karakter, deskripsikan kucing (penampilan,
kelakuan, apa yang pernah dilakukan). Juri bandingkan 2 baris soal
spesifisitas, perilaku nyata, humor. Pola juara one-liner: 1 adegan spesifik
+ twist penutup.

## 3 Konsep (sebelum kode)

### Konsep 1 — "Alarm 4 Pagi" ❌ DICORET (paling biasa saja)
> "My cat wakes me at 4 a.m. every day by sitting on my face until I feed him."
>
> Alasan dicoret: ini contoh LITERAL di brief bounty ("the 4 a.m. ritual").
> Setiap peserta bisa menulis variasi yang sama. Nol pembeda, nol twist —
> kalimat generik soal kucing yang membangunkan pemilik.

### Konsep 2 — "Pembunuh Tanaman"
> "My tabby murdered my monstera leaf by leaf, then slept in the empty pot
> like a trophy — the plant had it coming, apparently, for existing."
>
> Kuat: adegan spesifik (monstera, daun demi daun, pot kosong) + twist
> (pot kosong dipakai sebagai trofi). Kelemahan: "kejahatan terhadap
> tanaman" juga contoh di brief, jadi masih setengah generik. Cadangan.

### Konsep 3 — "Tuan Tanah" ✅ DIPILIH (paling berani)
> "Mochi, my grey tabby, collects rent in kibble, inspects me at 4 a.m. by
> sitting on my face, and evicted me from my own chair — I pay on time."
>
> Twist SUBVERSIF: relasi pemilik–hewan DIBALIK — kucingnya yang jadi tuan
> tanah, manusianya yang jadi penyewa dan membayar tepat waktu. Nama
> (Mochi) + warna (grey tabby) + tiga kejahatan spesifik (tagih sewa kibble,
> inspeksi 4 pagi di wajah, gusur dari kursi) = baris yang tidak bisa
> dipakai kucing lain. Twist penutup ("I pay on time") terlihat di akhir
> baris dan membalik ekspektasi: yang tunduk justru pemiliknya.

## Entry final
`Mochi, my grey tabby, collects rent in kibble, inspects me at 4 a.m. by sitting on my face, and evicted me from my own chair — I pay on time.`

## Keputusan desain program
- `main.py` deterministik: entry adalah konstanta string, bukan hasil
  random / LLM / input luar. Setiap run menulis byte yang identik.
- Validasi ketat sebelum tulis: entry harus non-empty, satu baris
  (tanpa `\n`/`\r` di dalam), ≤ 200 karakter, tanpa karakter kontrol.
- Output: `/output/entry.txt` (path standar harness program/v1; bisa
  di-override argumen `--output` untuk pengujian lokal).
- Exit non-zero + pesan jelas bila validasi gagal; tidak pernah menulis
  file setengah jadi.
