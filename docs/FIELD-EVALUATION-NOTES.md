# Catatan Evaluasi Mythos Arsenal — Memori Perbaikan

**Fungsi:** pengingat resmi untuk sesi upgrade berikutnya. Setiap kelemahan di bawah berasal dari kejadian nyata (benchmark Halodoc 2026-12-25, Sesi 6-12, 352 record ledger, 9 temuan), bukan dari teori. Sebelum memperbaiki repo, baca bagian B. Setelah suatu item diperbaiki, pindahkan ke bagian A lengkap dengan nomor komit.

**Aturan kerja (berlaku setiap sesi):**
1. Tidak menghapus fitur lama. Perbaikan bersifat tambahan atau restrukturisasi internal; kontrak publik (nama alat, bentuk balik lama) tetap jalan.
2. Setiap perbaikan wajib punya tes pengunci yang mereproduksi kegagalan lapangan.
3. Sebelum commit, jalankan keempat gerbang: unit test, validator bundle, selftest server, auditor laporan.
4. Setiap perubahan hitungan (bundle, alat, tes) harus disinkronkan ke README dan INSTALL.
5. Item baru yang ditemukan di lapangan dicatat di bagian B, jangan dikerjakan diam-diam.

---

## A. Sudah ditutup

Komit: `1a45d02` (1 Januari 2027) — terverifikasi di remote `main`.

| ID | Masalah | Bukti lapangan | Perbaikan | Tes pengunci |
|---|---|---|---|---|
| K-1 | `ct_subdomains` hanya bergantung pada crt.sh | crt.sh gagal 100 persen; satu panggilan 25.575 ms tanpa nama; phase 1 hanya terselamatkan oleh certspotter manual (16 nama) | Tangga fallback crt.sh → certspotter → hackertarget; setiap rung yang gagal dicatat di ledger | `test_ct_ladder_falls_back_when_crtsh_fails` |
| K-2 | User-Agent terhardcode | Program Halodoc mewajibkan UA memuat `security_researcher`; sesi harus monkeypatch modul util | Hook lingkungan `MYTHOS_ARSENAL_UA`; nilai CR/LF ditolak | `test_ua_env_hook` |
| K-3 | Classifier severity token-sniper mencocokkan kata `high` mentah | Dua temuan HIGH palsu dari `high z-index` pada CSS inline | Penanda severity eksplisit tetap mengklasifikasi; kata telanjang butuh jangkar severity/keamanan; prosa CSS tidak pernah mengklasifikasi | `test_severity_context_gate_kills_css_prose_fp` |
| K-4 | Ronde DNS menulis record NXDOMAIN identik | 210 dari 228 record adalah NXDOMAIN identik (sekitar 60 persen anggaran ronde) | `dns_resolve_batch`: satu record per host yang resolve, satu record collapse per kelas kegagalan identik | `test_dns_batch_collapses_identical_nxdomain` |
| K-5 | `http_probe` melempar exception saat jaringan mati | URLError pada api.prod membuat caller crash loop | Net-error ditangkap, dicatat sebagai record `network-error`, balikan `ok=false` + rid | `test_http_probe_net_error_is_structured_not_raised` |
| K-6 | Gerbang scope menolak tanpa penjelasan | `blogs.halodoc.io` ditolak karena wildcard `*.halodoc.io` (recon_only) membayangi baris in_scope yang lebih spesifik | Aturan most-restrictive-wins didokumentasikan; `scope_explain` mencantumkan semua kandidat, peringkat, kelas, dan aturan pemenang | `test_explain_names_the_shadowing_rule` |
| K-7 | Dua defect berbeda berbagi ID H-010 | Kegagalan anti-otomasi OTP dan takeover Leadpages sama-sama tercatat sebagai H-010 | `register` menolak duplikat surface+claim; `audit_ids` memeriksa berkas mentah untuk ID ganda dan celah penomoran | `test_register_refuses_duplicate_claim`, `test_audit_ids_surfaces_a_raw_duplicate_id` |
| K-8 | Instrumentasi dan dokumentasi tertinggal | 6 dari 10 alat tanpa kolom ms/ctx; README menyatakan 59 bundle/37 alat/277 tes padahal realita 62/48/332 | Waktu ditambahkan ke alat pasif dan probe; seluruh hitungan disinkronkan; versi dua bundle dinaikkan | Validator bundle + tes kemasan |

**Dampak neto:** 332 unit test (naik dari 324), 62 bundle lolos validator, 48 alat MCP, auditor PASS. Tidak ada skill atau alat yang dihapus; dua alat baru ditambahkan (`dns_resolve_batch`, `scope_explain`).

---

## B. Masih terbuka — kerjakan berurut

### B1. Cakupan organ rendah (13 dari 62)
- **Bukti:** rekor Sesi 12 (komit `96d112f`) mencatat 17 baris skill pada 11 sesi dan 13 dari 62 organ yang benar-benar menyala.
- **Sudah dikerjakan:** disiplin full-roster dibuat struktural — organ yang dieksekusi memuat kerangkanya dari bridge bundle yang tersinkron.
- **Belum:** cakupan belum menjadi gerbang. Tambahkan rasio organ tereksekusi terhadap roster di session log, dan tolak sesi yang tidak menjalankan organ wajib fase tersebut.
- **Ukuran sukses:** rasio cakupan tercetak di setiap akhir sesi dan dibandingkan dengan sesi sebelumnya.

### B2. Instrumentasi belum seragam
- **Bukti:** kolom ms/ctx kosong untuk sebagian besar alat pada lembar Metrik Skill.
- **Sudah dikerjakan:** alat pasif dan probe kini mengembalikan `ms`.
- **Belum:** `ctx_bytes` belum ada di semua alat. Standarkan amplop balik `ok, ms, ctx_bytes, rid` untuk seluruh alat MCP.
- **Ukuran sukses:** satu tes memastikan setiap alat mengembalikan keempat kunci.

### B3. State terpadu (P0-C)
- **Bukti:** handoff Sesi 38 menandai item ini TERBUKA; state Meta-Brain, Bug Hunter, dan Agent Architecture belum satu format.
- **Risiko:** resume antar sesi bisa kehilangan status atau membaca format lama.
- **Arah:** pohon `engagements/` dengan atomic writes; satu schema state untuk ketiganya; migrasi pembaca untuk format lama (jangan hapus format lama sebelum pembaca migrasi terbukti).
- **Ukuran sukses:** resume dari state sesi sebelumnya memuat kernel dan daftar hipotesis tanpa kehilangan baris.

### B4. Orchestrator runtime (P1)
- **Bukti:** handoff Sesi 38 menandai TERBUKA (fase 5 roadmap).
- **Risiko:** orkestrasi masih mengandalkan disiplin prompt, bukan mekanisme runtime.
- **Arah:** loader kernel di lapisan orkestrasi sudah ada (`get_skill` menyuntikkan binding); langkah berikutnya adalah eksekusi fase yang dipinjam dari state, bukan dari ingatan model.

### B5. CI GitHub terkunci billing
- **Bukti:** setiap run Actions gagal dengan pola yang sama — job dibuat, nol langkah berjalan.
- **Dampak:** gerbang hanya hijau di lokal; PR eksternal tidak terlindungi.
- **Aksi:** operator menyelesaikan billing akun GitHub. Tidak ada perbaikan kode yang bisa mengubah ini.

### B6. Fingerprint takeover belum lengkap
- **Bukti:** rekomendasi P2 benchmark — registry belum punya fingerprint Leadpages dan Figma Sites, sehingga H-001 tidak bisa dinaikkan kelas tanpa fingerprint bertanggal.
- **Arah:** tambahkan fingerprint bertanggal ke `references/takeover-signatures.md` dan uji pada lab sendiri; jangan klaim verifikasi pada penyedia pihak ketiga tanpa bukti.

### B7. Artefak besar masih keluar konteks
- **Bukti:** empat artefak terbesar total 1.083.440 byte; pembacaan penuh diperkirakan 270.860 token, digest 2.871 token (1,06 persen).
- **Sudah dikerjakan:** token-sniper menutup kasus ini dengan digest.
- **Belum:** belum ada aturan wajib yang menolak pembacaan penuh artefak di atas ambang tertentu. Tambahkan penolakan terstruktur di `http_probe`/`save_artifact` untuk artefak di atas 200 KB, arahkan ke digest.
- **Ukuran sukses:** artefak besar tidak pernah masuk konteks tanpa digest, terbukti oleh tes.

### B8. H-ID lintas program
- **Bukti:** tabrakan H-010 terjadi pada sesi berbeda; audit saat ini berbasis satu program.
- **Belum:** tidak ada registry lintas program. Tambahkan audit agregat pada tingkat engagement yang mendeteksi ID dan klaim yang sama di seluruh program.
- **Ukuran sukses:** `audit_ids` agregat melaporkan tabrakan lintas program.

---

## C. Pola kegagalan — cegah berulang

1. **Asumsi happy path.** Sumber tunggal, lingkungan tetap, jaringan selalu hidup. Setiap alat harus punya jalur gagal yang terstruktur dan tercatat.
2. **Heuristik buta konteks.** Kata kunci bukan temuan sampai konteksnya membuktikannya. Berlaku untuk severity, OTP, CORS, dan klasifikasi lain.
3. **Pembukuan tanpa ekonomi.** Append-only bukan append-segala-guna; ledger butuh mode collapse, dan ruang nama ID butuh audit.
4. **Kebijakan tanpa penjelasan.** Gerbang yang benar tetapi tidak bisa dijelaskan akan dilawan operatornya.
5. **Dokumentasi yang menjadi kegagalan diam.** Hitungan yang tertinggal mengubah keputusan pengguna dan perutean host agent.

---

## D. Linimasa kejadian (ringkas)

| Tanggal | Kejadian | Status |
|---|---|---|
| 2026-12-25 | Benchmark Halodoc: crt.sh gagal total, 210 NXDOMAIN, 2 HIGH palsu, UA monkeypatch, crash loop api.prod, shadowing scope | Diperbaiki di 1a45d02 |
| 2026-12-25 s.d. 2026-12-31 | Sesi 6-12: 9 temuan, termasuk H-010 ganda dan H-011 CORS bersyarat | Temuan dilaporkan; cacat pembukuan diperbaiki |
| 2026-12-28 | Antrean wave-two dan token-thrift selesai; CI mulai menunjukkan pola billing-lock | CI masih terbuka (B5) |
| 2027-01-01 | Komit 1a45d02: delapan kelemahan ditutup, hitungan disinkronkan | Selesai |

---

## E. Perintah gerbang (salin tempel)

```bash
cd repo/agentic-skills
python3 -m unittest discover -s arsenal/tests          # 332 test
python3 scripts/validate_skill.py --all                # 62 bundle, 1 warning
python3 -m arsenal.server --selftest                   # 48 alat MCP
python3 auditor/audit_report.py examples/worked-engagement/report.md
```

Jika salah satu gerbang merah, jangan commit. Perbaiki penyebabnya, bukan gejalanya.
