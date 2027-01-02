# unslop-UIUX

> **Unified UI/UX, AI-Agent UI, Motion, Video Showcase & Website Audit Skill Pack** by `yassardaffa1427-ai`.

`unslop-UIUX` menggabungkan **9 repository upstream** menjadi satu skill terpadu berkonsep *progressive disclosure* — jadi AI coding agent (Antigravity, Claude Code, Codex, Cursor, dll.) hanya memuat modul yang dibutuhkan agar hemat context dan tetap tajam.

---

## Automatic Module Routing & Compliance

Cukup tulis kebutuhan produk, misalnya `@unslop-uiux buat dashboard finance di Figma`. Agent wajib membaca semua modul yang relevan sebelum pengerjaan (Figma Designer, Icon System, Soft Polished UI, dan AffectUI jika ada AI chat). Standar Auto Layout, token, component variant, icon swap dan aksesibilitas berlaku otomatis.

Setelah implementasi, agent wajib memeriksa hasil aktual, memperbaiki temuan, dan menjalankan ulang validasi. Hasil akhir mencatat modul yang dipakai, bukti pemeriksaan, dan keterbatasan. Ini merupakan aturan workflow bagi agent, bukan jaminan teknis bahwa setiap platform akan selalu mematuhinya.

[Lihat aturan utama](./SKILL.md#automatic-module-routing-mandatory).

<p align="center">
  <img src="./assets/unslop-architecture.svg" alt="Unslop UIUX architecture: master skill, design, engineering, motion and QA modules, and validation loop" width="680" />
</p>

---

## Contoh Hasil

<p align="center">
  <img src="./assets/budgea-figma-example.jpg" alt="Contoh desain UI Budgea / Beranda di Figma hasil unslop-UIUX" width="100%" />
</p>

<p align="center">
  <sub>Contoh desain layar aplikasi finansial <b>Budgea / Beranda</b> di Figma (hierarchy bersih, visual hero ilustratif, grafik pengeluaran & daftar transaksi rapi).</sub>
</p>

### Contoh Hasil Modul `soft-polished-ui`

<p align="center">
  <img src="./assets/soft-polished-ui/weather-kpi-funnel.jpg" alt="Soft Polished UI - Weather Widgets, Total Project KPI & Engagement Funnel" width="100%" />
</p>
<p align="center">
  <sub>Widget cuaca (Temperature, Humidity, Pressure, UV Index, Wind, Sunrise/Sunset), <b>Total Project KPI</b>, dan <b>Engagement Funnel</b>.</sub>
</p>

<p align="center">
  <img src="./assets/soft-polished-ui/email-analytics-dashboard.jpg" alt="Soft Polished UI - Email Analytics Dashboard" width="100%" />
</p>
<p align="center">
  <sub>Dashboard analitik email: <b>Drafts & Performance Honeycomb</b>, <b>Delivery Heatmap</b>, <b>Onboarding Campaign</b>, <b>Leaderboard</b>, dan <b>Journey Metrics</b>.</sub>
</p>

<p align="center">
  <img src="./assets/soft-polished-ui/learning-platform-dashboard.jpg" alt="Soft Polished UI - Learning Platform Dashboard" width="100%" />
</p>
<p align="center">
  <sub>Dashboard platform belajar: <b>Learners on the Platform</b>, <b>Courses Rate</b>, <b>Top Learners</b>, dan <b>Learner Trends</b> radial chart.</sub>
</p>

---

## Isi & Sumber (14 Repositori)

| # | Modul / Referensi | Sumber GitHub | Fungsi Utama |
|---|---|---|---|
| 1 | `modules/affectui/` | [flohoeller/affectui](https://github.com/flohoeller/affectui) | Komponen UI untuk AI agent (agent trees, tool calls, traces, handoffs, approvals), theming, catalog & checklist |
| 2 | `modules/remotion-best-practices/` | [remotion-dev/skills](https://github.com/remotion-dev/skills) | Best practices video programatik Remotion (markup, captions, maps, interactivity, rendering) |
| 3 | `modules/figma-motion/references/motion.md` | [motiondivision/motion](https://github.com/motiondivision/motion) | Panduan Motion (`motion/react`, `motion`, `motion-v`) tergabung di `figma-motion` |
| 4 | `modules/figma-motion/references/lottie-web.md` | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | Panduan Lottie Web / Bodymovin JSON tergabung di `figma-motion` |
| 5 | `modules/figma-motion/references/anime.md` | [juliangarnier/anime](https://github.com/juliangarnier/anime) | Panduan Anime.js modern ESM tergabung di `figma-motion` |
| 6 | `modules/landing-page-design/` & `modules/figma-designer/` | [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) | Sistem desain landing page anti-slop, conversion copywriting, visual tokens & Figma design workflow |
| 7 | `modules/ui-video-showcase/` | [firmanjp/ui-video-showcase](https://github.com/firmanjp/ui-video-showcase) | Mengubah section React menjadi video produk sinematik 1080p MP4 (3D tilt, camera tour, depth of field) |
| 8 | `modules/audit-website/` | [squirrelscan/skills](https://github.com/squirrelscan/skills) | Website QA audit loop (380+ rules): `audit-website`, `accessibility-audit`, `performance-audit`, `seo-audit`, `broken-link-checker`, `launch-checklist`, `structured-data-audit`, `agent-experience-audit`, `security-headers`, `squirrelscan` |
| 9 | `modules/soft-polished-ui/` | Curated by `yassardaffa1427-ai` | Sistem desain **Soft Polished UI & Clean SaaS** (pastel card stages, 3+2 bento grids, pill-first controls, KPI/funnel cards, stacked folders, editorial serif/sans, mobile onboarding) |
| 10 | `modules/figma-motion/` | Unified by `yassardaffa1427-ai` | Modul animasi terpadu: aturan **Figma Motion Timeline** (keyframes, duration, easing, `TextStagger`, anti-premature-MP4) + referensi Motion, Lottie Web & Anime.js |
| 11 | `modules/icon-system/` | Inspired by [krystonschwarze/coolicons](https://github.com/krystonschwarze/coolicons) (MIT) | Aturan sistem icon: grid `24×24`, stroke `2px`, 5 varian (`Line`, `Duocolor`, `Duotone`, `Fill`, `Bulk`), profil `Round`/`Regular`/`Sharp`, & script audit icon Figma |
| 12 | `modules/code-to-design/` | Curated by `yassardaffa1427-ai` | Alur **Read Codebase First → Design** (routes, komponen, props, state, tokens, data nyata) + integrasi **interactive micro-animations** native opsional |
| 13 | `modules/design-to-code/` | Curated by `yassardaffa1427-ai` | Alur **Strict 1:1 Design-to-Code Slicing** dari Figma / Penpot / Framer / Sketch / screenshot — anti-halusinasi & larangan menambah elemen yang tidak perlu |
| 14 | [`modules/motion-reverse-engineering/`](./modules/motion-reverse-engineering/SKILL.md) | Curated by `yassardaffa1427-ai` with ChatGPT (OpenAI) | Analisis micro-interaction dari CSS/JS, runtime browser atau rekaman, motion spec berbasis bukti, implementasi ke project pribadi, serta QA motion |

> **Catatan ukuran repo:** `motion` (~1.67 GB), `lottie-web` (~358 MB), dan `anime` (~186 MB) adalah repositori library penuh sehingga diringkas menjadi referensi praktis di `references/` agar repo ini ringan, cepat di-clone, dan hemat token.

---

## Struktur Folder

```text
unslop-uiux-by-yasra/
├── SKILL.md                          # Master router & workflow unslop-UIUX
├── README.md                         # Dokumentasi & cara instalasi
├── CHANGELOG.md                      # Release notes
├── CONTRIBUTORS.md                  # Kontributor dan atribusi AI
├── LICENSE                           # Unlicense (hanya materi orisinal)
├── scripts/
│   └── validate_skill.py             # Validator frontmatter & local markdown links
├── assets/
│   ├── budgea-figma-example.jpg      # Contoh hasil desain UI di Figma
│   └── soft-polished-ui/             # Contoh hasil modul soft-polished-ui
├── modules/
│   ├── affectui/                     # Skill resmi affectUI
│   ├── audit-website/                # Koleksi skill audit website squirrelscan
│   ├── code-to-design/               # Alur baca context codebase -> design + micro-animations
│   ├── design-to-code/               # Alur slicing 1:1 dari Figma / alternatif Figma -> code
│   ├── figma-designer/               # Skill desain Figma
│   ├── figma-motion/                 # Skill animasi terpadu (Figma Motion Timeline + Motion, Lottie, Anime.js)
│   ├── icon-system/                  # Sistem icon (Coolicons 24×24, 2px stroke, 5 varian)
│   ├── landing-page-design/          # Skill landing page anti-slop
│   ├── motion-reverse-engineering/  # Analisis motion referensi dan implementasi
│   ├── remotion-best-practices/      # Router & referensi skill Remotion
│   ├── soft-polished-ui/             # Aturan UI Soft Polished UI & Clean SaaS
│   └── ui-video-showcase/            # Skill render video showcase React -> MP4
└── references/
    └── sources-and-licenses.md       # Atribusi lengkap & lisensi 9 sumber
```

---

## Motion Reverse Engineering v1.1 · Unslop v1.6.0

**Independent implementation required:** analisis referensi, spesifikasi motion terukur, kode modular buatan sendiri, lalu verifikasi tujuh quality gate. Tidak boleh mengganti implementasi dengan salinan production bundle. Pastikan deployment memakai source target yang benar. Video/GIF hanya bila diminta.

- [Completion gates](./modules/motion-reverse-engineering/references/completion-gates.md)
- [Handoff validator](./modules/motion-reverse-engineering/scripts/check_handoff.py)
- [Standalone Motion Reverse Engineering](https://github.com/yassardaffa1427-ai/Reverse-motion-engineering)
- [Independent Motion Lab sample](https://github.com/yassardaffa1427-ai/Reverse-motion-engineering/tree/main/examples/motion-lab)

Contoh prompt: *Analisis hover card dan scroll animation dari website referensi, lalu adaptasikan ke project Framer saya.* Skill akan membaca konteks project, memeriksa perilaku animasi referensi, memisahkan nilai terukur dari estimasi, dan mengimplementasikan motion sesuai design system project. Mendukung native CSS/WAAPI, library motion yang sudah digunakan, Framer, serta handoff motion ke Figma.

## Cara Install

### Antigravity / `~/.agents/skills/`

```bash
git clone https://github.com/yassardaffa1427-ai/unslop-uiux-by-yasra.git ~/.agents/skills/unslop-uiux
```

Atau install khusus di dalam project (workspace):

```bash
git clone https://github.com/yassardaffa1427-ai/unslop-uiux-by-yasra.git .agents/skills/unslop-uiux
```

### Claude Code / Cursor / Codex

Arahkan ke folder skills agent kamu (mis. `~/.claude/skills/unslop-uiux`), lalu agent akan otomatis membaca `SKILL.md` sebagai entry point.

---

## Validasi

Pastikan frontmatter `SKILL.md` dan semua tautan lokal valid:

```bash
python scripts/validate_skill.py
```

---

## Kontributor

Lihat [CONTRIBUTORS.md](./CONTRIBUTORS.md) untuk maintainer dan kontribusi AI (ChatGPT/Codex & Gemini).

## Lisensi & Atribusi

[LICENSE](./LICENSE) (Unlicense) hanya berlaku untuk materi orisinal yang dapat didedikasikan ke domain publik oleh penulisnya. Materi upstream tetap tunduk pada hak cipta dan lisensi masing-masing. Lihat [NOTICE.md](./NOTICE.md) dan [references/sources-and-licenses.md](./references/sources-and-licenses.md) untuk pemetaan dan salinan lisensi.

Materi Remotion mengikuti [Remotion License](./modules/remotion-best-practices/LICENSE.md), bukan MIT atau Unlicense. Izin redistribusi materi Remotion yang disertakan belum dikonfirmasi; verifikasi izin yang berlaku atau kecualikan materi tersebut sebelum distribusi ulang.
