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

### Gelombang 1 — komit `1a45d02`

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

### Gelombang 2 — komit `aba9175`

| ID | Masalah | Bukti lapangan | Perbaikan | Tes pengunci |
|---|---|---|---|---|
| B1 | Cakupan organ tidak pernah diukur instrumen | Rekor Sesi 12: 17 baris skill pada 11 sesi, 13 dari 62 organ menyala | `session_log.metrics` menghitung roster, organ tereksekusi, rasio, dan daftar organ yang tidak jalan; `render` mencetak tabel cakupan | `test_coverage_counts_executed_organs_against_roster` |
| B2 | Amplop balik alat tidak standar | 6 dari 10 alat tanpa `ms`; tidak ada alat yang mengembalikan ukuran konteks | `util.envelope` menambahkan `ok`, `ms`, `ctx_bytes` ke semua alat jaringan: ct_subdomains, dns_resolve, dns_resolve_batch, http_probe, content_discover, api_introspect, js_analyze | `test_network_tools_return_the_envelope` |
| B6 | Registry takeover belum punya fingerprint Leadpages | H-001 tidak bisa dinaikkan kelas tanpa fingerprint bertanggal | Baris Leadpages ditambahkan dengan bukti lapangan 2026-12-25 (marker 404 "No page is linked to this domain." + sibling yang sudah diklaim); Figma Sites ditandai jangan diklaim sampai marker teramati | Tabel signature + catatan larangan klaim |
| B7 | Artefak besar bisa terbaca penuh ke konteks | Empat artefak 1.083.440 byte; pembacaan penuh 270.860 token vs digest 2.871 | Artefak di atas 200 KB ditandai `artifact_oversize` + `digest_hint`; bukti tetap disimpan di disk, tidak masuk konteks | `test_oversize_artifact_is_flagged_not_read` |
| B8 | Audit H-ID hanya per program | Tabrakan H-010 terjadi lintas sesi/program | `hypotheses.audit_ids_aggregate` memeriksa semua engagement dan melaporkan klaim yang sama di lebih dari satu program; audit per program kini hanya menghitung baris registrasi (baris closure bukan duplikat) | `test_aggregate_audit_sees_cross_program_claim` |

**Dampak neto gelombang 2:** 336 unit test (naik dari 332), validator PASS 62 bundle, selftest 48 alat, auditor PASS. Tidak ada fitur lama yang dihapus.

### Gelombang 3 — komit `5414692`

| ID | Masalah | Bukti | Perbaikan | Tes pengunci |
|---|---|---|---|---|
| B1-residual | Cakupan diukur tapi tidak ditegakkan | Sesi bisa ditutup tanpa organ wajib fase | `session_log.coverage_gate(program, phase)` mengembalikan organ wajib yang belum tereksekusi; daftar minimum per fase tercatat di `PHASE_MINIMUM_ORGANS` | `test_coverage_gate_refuses_a_phase_missing_mandatory_organs` |
| B9 | Hitungan README bisa tertinggal lagi | Drift 59/37/277 baru ketahuan saat diaudit | Tes membaca README dan membandingkan angka bundle/alat/tes dengan realita direktori skills, anotasi `@mcp.tool()`, dan metode `test_` | `test_readme_counts_are_locked_to_reality` |
| Baru | Installasi tidak punya satu perintah pemeriksaan | Operator harus menebak corpus, scope, dan ledger saat memasang | `mythos-arsenal --doctor`: corpus, scope.csv, ledger writable, dnspython opsional, registry MCP; WARN tidak menggagalkan, FAIL menggagalkan | `test_doctor_passes_on_a_complete_install`, `test_doctor_fails_when_the_corpus_is_missing` |
| B10 | `ctx_bytes` belum dijelaskan | Operator tidak tahu cara memakai angka itu | Paragraf amplop balik di `token-thrift/references/session-economy.md` dan `bundle-map.md`, termasuk pengecualian alat tata kelola | Validator + doktrin |

**Dampak neto gelombang 3:** 340 unit test, validator PASS 62 bundle, selftest 48 alat, auditor PASS.

---

## A2. Sudah tersedia sebelum catatan ini (diverifikasi ulang)

Dua item yang sempat dicurigai terbuka ternyata sudah ada di repo. Jangan dikerjakan ulang:

- **State terpadu (P0-C).** `arsenal/orchestrator.py` sudah menyimpan satu schema `mythos-engagement-state/1` di `engagements/<program>/state.json`, dengan atomic write (`tmp + os.replace`), angka ledger yang dihitung ulang dari ledger (bukan dari kata caller), deteksi divergensi saat resume, dan phase gate yang menolak transisi tanpa record exit-gate. Ini menutup kebutuhan state Meta-Brain/Bug Hunter/Agent Architecture dalam satu format.
- **Orchestrator runtime (P1).** `orchestrate`, `phase_advance`, dan `state_resume` sudah menjalankan kontrak fase dari ledger. Eksekusi tetap di tangan operator karena doktrin generator/verifier memisahkan pembuat klaim dari penverifikasi; tidak ada executor otonom yang hilang, yang hilang justru kalau executor otonom ditambahkan.

---

## B. Masih terbuka — kerjakan berurut

### B5. CI GitHub terkunci billing
- **Bukti:** setiap run Actions gagal dengan pola yang sama — job dibuat, nol langkah berjalan.
- **Dampak:** gerbang hanya hijau di lokal; PR eksternal tidak terlindungi.
- **Aksi:** operator menyelesaikan billing akun GitHub. Tidak ada perbaikan kode yang bisa mengubah ini.

### B6-residual. Marker Figma Sites belum terverifikasi
- **Bukti:** lapangan hanya melihat Figma Sites yang sudah diklaim (academy, halocoins, research); tidak ada marker unclaimed yang teramati.
- **Aturan:** jangan tambahkan baris Figma ke tabel signature sebelum marker bertanggal direkam dari observasi terkendali. Klaim tanpa marker adalah hallucination risk.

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
| 2027-01-02 | Komit aba9175: cakupan organ, amplop alat, penjaga artefak besar, audit lintas program, fingerprint Leadpages | Selesai |
| 2027-01-02 | Gelombang 3: gerbang cakupan, tes kunci hitungan, `--doctor`, dokumentasi amplop | Selesai |

---

## E. Perintah gerbang (salin tempel)

```bash
cd repo/agentic-skills
python3 -m unittest discover -s arsenal/tests          # 340 test
python3 scripts/validate_skill.py --all                # 62 bundle, 1 warning
python3 -m arsenal.server --selftest                   # 48 alat MCP
python3 auditor/audit_report.py examples/worked-engagement/report.md
```

Jika salah satu gerbang merah, jangan commit. Perbaiki penyebabnya, bukan gejalanya.
