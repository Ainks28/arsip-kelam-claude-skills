# Skill Claude ARSIP KELAM

Kumpulan 5 skill untuk aplikasi Claude, dibuat orisinal untuk channel YouTube **ARSIP KELAM** (misteri & sejarah). Fungsinya:

1. **arsip-kelam-script-writer** — menulis naskah utuh (Shorts 60-120 detik & video panjang 8-10 menit).
2. **arsip-kelam-title-generator** — membuat tepat 10 judul yang bikin penasaran.
3. **arsip-kelam-shorts-splitter** — memecah satu video panjang menjadi tepat 5 Shorts.
4. **arsip-kelam-comment-replies** — draft balasan komentar sesuai isi komentarnya.
5. **arsip-kelam-retention-analyst** — analisis YouTube Studio, terutama titik penonton berhenti.

## Pasang di aplikasi Claude (claude.ai / Claude Desktop)

Skill di-upload satu per satu sebagai file ZIP. File ZIP siap upload ada di folder `dist/`.

1. Buka Claude di komputer (upload skill dilakukan dari web/desktop; sesudah terpasang, skill mengikuti akun Claude kamu).
2. Nyalakan eksekusi kode: **Settings > Capabilities > Code execution and file creation** (di tampilan baru namanya **Create and edit files**).
3. Buka **Customize > Skills**.
4. Klik tombol **+**, pilih **Create skill**, lalu **Upload a skill**.
5. Pilih satu file ZIP dari folder `dist/`, misalnya `arsip-kelam-script-writer.zip`.
6. Skill muncul di daftar; pastikan saklarnya menyala (on).
7. Ulangi langkah 4-6 untuk 4 ZIP lainnya.

Catatan: ZIP harus berisi folder skill di tingkat teratas (mis. `arsip-kelam-script-writer/SKILL.md`), bukan file lepas. ZIP di `dist/` sudah dibuat dengan struktur itu. Nama folder sama persis dengan `name` di `SKILL.md`.

## Cara pakai

Sesudah terpasang, cukup minta seperti biasa di chat Claude, skill yang cocok akan dipakai otomatis. Contoh:

- "Buatkan naskah Shorts 90 detik tentang Candi Sukuh, video berikutnya Tiang Besi."
- "Buatkan 10 judul untuk video Gunung Padang."
- "Pecah naskah video panjang ini jadi 5 Shorts: [tempel naskah]"
- "Buatkan draft balasan untuk komentar-komentar ini: [tempel komentar]"
- "Analisis data YouTube Studio ini, di mana penonton berhenti: [tempel data/screenshot]"

## Pasang di Claude Code (opsional)

Salin folder skill dari `skills/` ke `~/.claude/skills/` (semua proyek) atau `.claude/skills/` di dalam satu proyek.

## Struktur repo

```
arsip-kelam-claude-skills/
  README.md
  skills/
    arsip-kelam-script-writer/SKILL.md
    arsip-kelam-title-generator/SKILL.md
    arsip-kelam-shorts-splitter/SKILL.md
    arsip-kelam-comment-replies/SKILL.md
    arsip-kelam-retention-analyst/SKILL.md
  dist/
    arsip-kelam-script-writer.zip
    arsip-kelam-title-generator.zip
    arsip-kelam-shorts-splitter.zip
    arsip-kelam-comment-replies.zip
    arsip-kelam-retention-analyst.zip
```

## Aturan channel yang tertanam di skill

Hook 3 detik tanpa salam/intro, tanpa frasa "dengarkan sampai tuntas", fakta bersumber dan teori dilabeli teori, Shorts 60-120 detik slot 12.00 & 19.00 WIB, video panjang 8-10 menit tiap 3 hari, penutup menyebut video berikutnya yang benar-benar tayang sesudahnya, caption + tepat 5 hashtag, dan analisis retensi tanpa janji FYP/trending.

Isi skill ini tulisan orisinal untuk ARSIP KELAM; bukan salinan karya orang lain.
