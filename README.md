# Admin Shooter

Game arcade bertema luar angkasa yang dibuat menggunakan Python dan Pygame. Kendalikan pesawat, tembak UFO, dan hindari UFO serta asteroid yang melintas.

## Persyaratan

- Python 3.9 atau lebih baru
- pip

## Instalasi

1. Clone repository dan masuk ke foldernya:

   ```bash
   git clone https://github.com/riansio/admin-shooter.git
   cd admin-shooter
   ```

2. (Opsional, disarankan) Buat dan aktifkan virtual environment:

   **Windows (Command Prompt):**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Pasang dependencies dari `requirements.txt`:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Menjalankan game

Dari folder repository, jalankan:

```bash
python shooter_game.py
```

Jika sistem menggunakan perintah `python3`, jalankan `python3 shooter_game.py`.

## Cara bermain

- **Panah kiri / panah kanan**: gerakkan spaceship.
- **Space**: tembak.
- Hancurkan UFO untuk mendapatkan poin; capai **10 poin** untuk menang.
- Hindari tabrakan dengan UFO dan asteroid. Pemain memulai dengan **3 nyawa**.
- Setiap UFO atau asteroid yang melewati bagian bawah layar dihitung sebagai musuh lolos. Kalah jika **10 musuh** lolos.
- Maksimal **5 tembakan** sebelum senjata reload selama **3 detik**.
- Setelah hasil game ditampilkan, ronde baru dimulai otomatis setelah **3 detik**.
- Tutup jendela game untuk keluar.

## Aset

Aset gambar dan latar ruang angkasa berada di folder `assets/`. Game juga membuat ambience ruang angkasa berdurasi panjang ketika dijalankan jika file audio ambience belum tersedia.
