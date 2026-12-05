#!/usr/bin/env python3
"""Nara dan Awan yang Tersesat -- cerita pendek untuk animasi AI.

Entrypoint for make.fun bounty
u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6
("Cerita Pendek Terbaik untuk Animasi AI").

Runs with no arguments, no network, no randomness, no wall-clock use.
Writes the animation-ready short story (in Indonesian) to the output
directory named by MAKEFUN_OUTPUT_DIR (default /output) and exits 0.
The output is byte-identical across reruns.
"""

import os
import sys

OUTPUT_FILENAME = "nara-dan-awan-yang-tersesat.md"

STORY = """# Nara dan Awan yang Tersesat

**Cerita pendek untuk animasi AI — Bahasa Indonesia**
**Durasi animasi yang disarankan:** 4–5 menit
**Genre:** Fantasi hangat, keluarga
**Tokoh:** Nara (9 tahun), Bubu (awan kecil), Ibu, Pak Tani Wiryo

---

## Logline

Di sebuah desa pegunungan yang sudah sebulan tidak turun hujan, Nara
(9 tahun) menemukan awan kecil yang jatuh di kebunnya. Ia membantunya
pulang ke langit — dan belajar bahwa menolong kadang berarti berani
melepaskan.

---

## Desain Tokoh

- **Nara:** 9 tahun, rambut dikepang dua, memakai kemeja kuning dan
  celana pendek biru, selalu membawa botol kaca bekas untuk menampung
  embun pagi. Gerakannya cepat, penasaran, dan pemberani.
- **Bubu:** Awan kecil seukuran bola sepak, putih berbulu halus, dengan
  dua mata bulat hitam dan pipi merona. Ia tidak bisa bicara — ia
  berkomunikasi dengan bunyi "bu... bu..." dan mengubah bentuk:
  membesar saat senang, mengecil dan bergetar saat takut, meneteskan
  hujan kecil saat sedih.
- **Ibu:** Perempuan lembut berselendang hijau, suaranya tenang.
- **Pak Tani Wiryo:** Petani tua bertopi jerami, kumis putih, berjalan
  pelan dengan tongkat kayu.

## Latar

Desa Langit, sebuah desa kecil di lereng gunung. Rumah-rumah kayu
beratap seng, sawah bertingkat, dan di puncak bukit berdiri mercusuar
tua yang sudah lama tidak menyala. Langit cerah tanpa awan selama
sebulan penuh.

---

## Adegan 1 — Desa yang Haus (Pagi, 0:00–0:35)

**Visual:** Kamera menyapu sawah bertingkat yang retak dan kering
di bawah matahari pagi. Daun-daun padi terkulai. Di kejauhan, langit
biru kosong tanpa satu pun awan.

**Aksi:** Nara berjalan di pematang sawah sambil memungut botol kaca
kosong. Ia menengadah, menutupi mata dari silau matahari.

**Dialog:**

> **Nara:** (menghela napas) "Sudah tiga puluh hari, Bu. Langit
> lupa cara hujan."
>
> **Ibu:** (dari beranda rumah, sambil menjemur kain) "Langit tidak
> lupa, Nak. Mungkin ia sedang mencari jalan pulang juga."

**Suara:** Angin kering, langkah kaki di tanah retak, burung
yang berkicau pelan.

---

## Adegan 2 — Sesuatu Jatuh dari Langit (Pagi, 0:35–1:10)

**Visual:** Langit biru tiba-tiba bergetar. Sebuah titik putih kecil
jatuh melesat seperti bintang siang hari, meninggalkan jejak uap
tipis, lalu... *PLOP!* — mendarat di tumpukan jerami di kebun Nara.

**Aksi:** Nara berlari. Jerami bergoyang. Dari balik jerami muncul
dua mata bulat hitam yang mengintip takut-takut. Awan kecil itu
menggigil, lalu bersin — *hatchi!* — dan hujan kecil menetes di atas
kepala Nara.

**Dialog:**

> **Nara:** (tertawa, mengusap wajahnya yang basah) "Kamu... awan?
> Awan betulan?"
>
> **Bubu:** "Bu... bu..."

**Suara:** Desing jatuh, bunyi lembut seperti kapas, tetes hujan
kecil yang berirama.

---

## Adegan 3 — Rahasia di Kamar (Siang, 1:10–1:50)

**Visual:** Kamar Nara yang hangat: jendela kayu, poster langit
buatan tangan, dan Bubu yang bersembunyi di dalam baskom, meniru
bentuk bantal.

**Aksi:** Nara memberi Bubu minum dari botol embunnya. Bubu meminum
dengan lahap, lalu mengembang menjadi dua kali lebih besar dan
melayang gembira mengelilingi kamar. Nara buru-buru menutup jendela
saat Ibu memanggil dari bawah.

**Dialog:**

> **Nara:** (berbisik) "Kamu harus sembunyi. Kalau orang desa tahu
> ada awan di sini, mereka akan memerasmu sampai kering."
>
> **Bubu:** (mengecil, bergetar) "Bu..."
>
> **Nara:** "Tenang. Aku janji, aku akan membantumu pulang ke langit."

**Suara:** Tawa tertahan, derit jendela kayu, detak jam dinding.

---

## Adegan 4 — Mendaki Bukit Mercusuar (Sore, 1:50–2:40)

**Visual:** Kamera mengikuti dari belakang: Nara mendaki jalan batu
menuju mercusuar tua di puncak bukit, Bubu melayang di atas bahunya
seperti balon kecil. Di bawah, desa tampak mungil; di atas, langit
mulai berubah jingga.

**Aksi:** Jalan licin, Nara terpeleset — Bubu cepat-cepat mengembang
menjadi bantal awan dan menangkapnya. Mereka tertawa. Pak Tani Wiryo
muncul di tikungan, menatap Bubu dengan mata membelalak, lalu
tersenyum dan memberi mereka bekal roti.

**Dialog:**

> **Pak Tani Wiryo:** "Jadi ini dia si pencuri hujan kita. Pergilah,
> Nak. Langit itu tinggi, tapi kaki yang berani selalu sampai."
>
> **Nara:** "Terima kasih, Pak Wiryo!"

**Suara:** Langkah di batu, angin sore, bunyi roti yang dibungkus
kertas.

---

## Adegan 5 — Badai Kecil (Senja, 2:40–3:20)

**Visual:** Di puncak bukit, langit mendadak gelap. Angin kencang
menerbangkan topi jerami Pak Wiryo yang tertinggal di pagar.
Bubu bergetar hebat, mengecil sampai seukuran kepalan tangan.

**Aksi:** Nara memeluk Bubu erat-erat dan bersembunyi di balik
mercusuar. Petir jauh menyambar — bukan petir marah, melainkan
cahaya hangat yang memanggil. Dari balik awan gelap, terdengar suara
gemuruh yang lembut, seperti ibu yang memanggil anaknya pulang.

**Dialog:**

> **Nara:** (menggenggam Bubu) "Jangan takut. Itu keluargamu.
> Mereka mencarimu selama ini."
>
> **Bubu:** (bergetar, lalu mengembang perlahan) "Bu... bu!"

**Suara:** Angin kencang yang mereda, gemuruh jauh, detak jantung
Nara yang pelan-pelan tenang.

---

## Adegan 6 — Perpisahan di Langit (Senja, 3:20–4:10)

**Visual:** Mercusuar tua tiba-tiba menyala — cahayanya hangat dan
keemasan, menembus awan. Sekumpulan awan besar turun perlahan,
berbentuk seperti keluarga yang membuka lengannya. Bubu melayang
naik, berputar-putar gembira, lalu berhenti di tengah jalan dan
menoleh ke bawah, ke arah Nara.

**Aksi:** Bubu turun sekali lagi, mengusap pipi Nara dengan ujungnya
yang lembut dan dingin, lalu melayang naik bergabung dengan
keluarganya. Awan-awan itu berkumpul, menggelap, dan... hujan turun.
Bukan hujan deras yang menakutkan — hujan pertama setelah sebulan,
jatuh pelan-pelan seperti tepukan tangan langit.

**Dialog:**

> **Nara:** (menengadah, tersenyum sambil menangis) "Pulanglah,
> Bubu. Terima kasih sudah mampir ke kebunku."
>
> **Bubu:** (dari langit, untuk terakhir kalinya) "Buuu...!"

**Suara:** Hujan yang menetes di atap seng, di daun, dan di sawah
yang kering — suara paling indah yang pernah didengar desa itu.

---

## Adegan 7 — Pagi Setelah Hujan (Pagi, 4:10–4:45)

**Visual:** Desa Langit di pagi hari: sawah berkilau, embun di
mana-mana, pelangi tipis di atas mercusuar. Nara berdiri di kebun,
botol kacanya kini penuh air hujan.

**Aksi:** Ibu memeluk Nara dari belakang. Pak Tani Wiryo tersenyum
sambil menengadah. Di langit, di antara awan-awan putih, tampak
satu awan kecil yang berbentuk hati, melayang sebentar lalu
menghilang ke balik gunung.

**Dialog:**

> **Ibu:** "Lihat, Nak. Langit tidak lupa. Ia hanya menunggu
> seseorang yang berani menolongnya pulang."
>
> **Nara:** (mengangkat botolnya ke langit) "Untukmu, Bubu!"

**Suara:** Burung berkicau, air menetes dari daun, musik lembut
yang hangat.

---

## Penutup

**Teks di layar:** *"Kadang, menolong berarti berani melepaskan."*

**Visual terakhir:** Kamera naik perlahan dari kebun Nara menuju
langit biru yang kini penuh awan putih — dan satu awan kecil yang
melambai.

---

## Catatan Produksi untuk Animasi AI

- **Gaya visual:** Animasi 3D lembut ala film keluarga, warna hangat,
  cahaya matahari pagi yang keemasan, tekstur awan seperti kapas.
- **Konsistensi tokoh:** Nara selalu memakai kemeja kuning dan
  kepang dua; Bubu selalu putih dengan mata bulat hitam dan pipi
  merona — jangan ubah warna atau bentuknya antar adegan.
- **Gerakan kunci:** Bubu mengembang saat senang, mengecil saat
  takut, menetes saat sedih — jadikan ini bahasa tubuh utamanya.
- **Transisi:** Setiap adegan berakhir dengan langit sebagai jembatan
  visual ke adegan berikutnya (langit pagi → langit siang → jingga
  sore → gelap senja → pagi setelah hujan).
- **Durasi per adegan:** Ditulis di kepala setiap adegan; total
  sekitar 4–5 menit, cocok untuk film pendek animasi AI.
- **Tanpa kekerasan:** Tidak ada tokoh jahat; konfliknya adalah alam
  dan rasa takut, diselesaikan dengan keberanian dan kebaikan.

---

*Ditulis untuk make.fun — "Cerita Pendek Terbaik untuk Animasi AI"
(u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6).*
"""


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    os.chmod(out_path, 0o644)
    print("wrote %s (%d bytes)" % (out_path, len(STORY.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
