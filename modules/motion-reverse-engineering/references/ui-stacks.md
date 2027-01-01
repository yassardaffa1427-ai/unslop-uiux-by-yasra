# UI Stacks · studi micro-interaction

Sumber pengamatan adalah [landing page UI Stacks](https://uistacks.dev/) pada 1 Januari 2027. Pengujian memakai Chromium desktop 1280 × 800. Tampilan mobile 390 × 844 juga diperiksa pada salinan lokal. Gunakan temuan ini sebagai contoh metode. Ukur ulang setiap situs tujuan.

## 1. Temuan yang bisa direproduksi

| Pemicu | Perubahan | Durasi CSS dan kurva | Bukti |
|---|---|---|---|
| Pointer masuk ke ikon Codex | Ikon naik 3 px, lalu kembali saat pointer keluar | 200 ms, `cubic-bezier(.3,1.5,.5,1)` | CSS dan event masuk/keluar |
| Tooltip ikon | Opacity 0 → 1, offset Y 4 → 0 px. Posisi X tetap terpusat | Opacity 150 ms, translate 200 ms, keduanya `ease` | Computed style dan event |
| Scroll desktop | Tinggi navigasi 60 → 52 px, lebar maksimum 1240 → 1192 px, turun 12 px, latar transparan menjadi buram | 300 ms, `cubic-bezier(.22,1,.36,1)` | Kelas CSS responsif dan transisi header |
| Perubahan warna tautan | Warna teks mengikuti state aktif atau hover | 150 ms, `cubic-bezier(.4,0,.2,1)` | Computed style pada tautan |
| Lebar beberapa elemen span | 23 event awal untuk properti width dengan kurva yang sama | 240 ms, `cubic-bezier(.4,0,.1,1)` | Event global. Identitas tiap komponen belum terkonfirmasi |

Kurva ikon melewati nilai 1 sebelum berhenti. Efek pantulan ringan ini bisa dibuat dengan CSS. Data tersebut tidak membuktikan adanya mesin spring. Untuk tooltip, pisahkan durasi opacity dan posisi agar kedua properti dapat selesai pada waktu berbeda.

## 2. Membaca jejak event

Dari 370 event, ada 149 transitionrun, 148 transitionend, 56 animationstart, 15 pointerover, dan 2 click. Jumlah itu mencakup animasi latar. Satu interaksi dapat menggerakkan banyak properti. Selisih jumlah awal dan akhir belum membuktikan bug.

Contoh dari trace desktop, dengan waktu relatif terhadap awal navigasi browser.

| Waktu (ms) | Event | Observasi |
|---|---|---|
| 14866 | Ikon mulai bergerak | translate 0 px |
| 14941 | Tooltip mulai muncul | translate -50% 4px, opacity 0 |
| 15286 | Ikon selesai naik | translate 0px -3px |
| 15421 | Tooltip selesai muncul | translate -50%, opacity 1 |
| 15743 | Ikon mulai kembali | translate 0px -3px |
| 16154 | Ikon kembali | translate none |

Selisih 420 ms antara dua callback ikon mencakup penjadwalan browser. Durasi yang dideklarasikan tetap 200 ms. Jangan menyalin 420 ms sebagai token atau menyimpulkan delay 75 ms dari dua timestamp. Periksa transition-delay, elapsedTime, serta sampel frame bila tersedia.

## 3. Langkah audit untuk proyek berikutnya

1. Ambil sampel saat idle. Batasi pencatatan ke komponen dan turunannya. Beri ID lokal stabil pada tiap elemen. Log tipe event, pseudo-element, properti, waktu, elapsedTime, delay dan posisi. Hindari merekam input pengguna.
2. Picu satu aksi per percobaan. Ulangi minimal dua kali, termasuk pembalikan sebelum selesai. Pantau transitioncancel dan animationcancel. Cocokkan awal dan akhir berdasarkan elemen, properti, pseudo-element dan urutan, bukan nama tag saja.
3. Untuk header, ukur tepat sebelum dan sesudah perubahan state scroll, lalu uji scroll balik. Ambang scroll asli belum diukur pada studi ini. Jangan memakai angka dari demo lain sebagai hasil observasi.
4. Gulir bertahap sampai footer. Buka menu, pencarian, tab dan accordion agar aset yang dimuat belakangan ikut diuji. Catat kegagalan jaringan dan error JavaScript. Uji ulang dengan cache kosong.
5. Bandingkan desktop dan mobile pada state yang sama. Pisahkan variasi waktu, misalnya countdown dan posisi carousel, dari perubahan layout.
6. Serahkan tabel hasil, perubahan yang dibuat, hasil uji dan bagian yang belum pasti. Gunakan log teks sebagai bukti standar.

## 4. Cakupan uji dan batas pembuktian

**Studi historis:** Angka pengukuran berguna sebagai contoh analisis. Salinan lokal yang diuji merupakan snapshot build publik Next.js, bukan implementasi mandiri. Jangan menilainya sebagai kelulusan gerbang independent implementation atau deployment parity. Port snapshot adalah 4174; identitas project pada port 5173 belum terverifikasi. Gunakan temuan sebagai spesifikasi lalu buat komponen target dengan kode sendiri.

Pada salinan lokal, menu Components, pencarian dengan tombol /, tab Charts dan Agents, opsi harga kedua, FAQ kedua, serta menu mobile merespons. Lebar dokumen mobile sama dengan viewport 390 px. Kode tambahan untuk demo dan indeks pencarian baru diminta setelah interaksi. Pengamatan ini tidak mencakup layanan akun, pembayaran atau seluruh hasil pencarian.

Pengujian lanjutan untuk proyek tujuan mencakup fokus keyboard, layar sentuh, preferensi reduced motion dan interupsi cepat. Catat terpisah bila belum diuji.
