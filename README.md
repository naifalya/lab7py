# Object-Oriented Programming (OOP) 

Program ini adalah aplikasi sederhana untuk mengelola daftar nilai mahasiswa menggunakan konsep Object-Oriented Programming (OOP) dalam Python. Program ini dapat menambah, menampilkan, menghapus, dan mengubah data mahasiswa beserta nilainya.

Fitur Program:

-Tambah Data: Menambahkan data mahasiswa baru beserta nilai tugas, UTS, dan UAS

-Tampilkan Data: Menampilkan seluruh daftar nilai mahasiswa dalam bentuk tabel

-Hapus Data: Menghapus data mahasiswa berdasarkan nama

-Ubah Data: Mengubah data mahasiswa yang sudah ada berdasarkan nama

## Diagram Class
```
+----------------------------------+
|     DaftarNilaiMahasiswa         |
+----------------------------------+
| - data : list                    |
+----------------------------------+
| + tambah(nama, nilai)            |
| + tampilkan()                    |
| + hapus(nama)                    |
| + ubah(nama, nilai_baru)         |
+----------------------------------+
```

## Penjelasan Diagram Class:

- Nama Class: `DaftarNilaiMahasiswa`
  
- Atribut:
  -  `data_mahasiswa`: List untuk menyimpan data mahasiswa (dictionary)

- Method:
  - `__init__()`: Constructor untuk inisialisasi list kosong
  - `tambah()`: Menambah data mahasiswa baru
  - `tampilkan()`: Menampilkan semua data mahasiswa
  - `hapus(nama)`: Menghapus data berdasarkan nama
  - `ubah(nama)`: Mengubah data berdasarkan nama
 
## Flowchart Program
```
                 +----------------------+
                 |       Mulai          |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 |     Menu Utama       |
                 +----------------------+
              /       |        |        \
             v        v        v         v

   +-----------+  +-----------+  +------------+  +------------+
   | Tambah    |  | Tampilkan |  |   Hapus    |  |    Ubah    |
   +-----------+  +-----------+  +------------+  +------------+
         |               |              |              |
         v               v              v              v

   Input nama & nilai    Tampilkan      Input nama     Input nama &
   Masukkan ke list      seluruh data   Hapus jika ada Ubah nilai

                            \            |             /
                             \           |            /
                              +----------+-----------+
                                         |
                                         v
                             +-----------------------+
                             |     Kembali ke Menu   |
                             +-----------------------+
                                         |
                                         v
                                 +---------------+
                                 |    Selesai    |
                                 +---------------+
```

## Penjelasan Program
1. Class DaftarNilaiMahasiswa

Class ini adalah inti dari program yang mengelola semua operasi data mahasiswa.

**Constructor** `__init__()`

  ```Python
  def __init__(self):
      self.data_mahasiswa = []
  ```
- Menginisialisasi atribut data_mahasiswa sebagai list kosong
- List ini akan menyimpan dictionary yang berisi data setiap mahasiswa

**Method** `tambah()`

- Meminta input data mahasiswa: nama, NIM, dan nilai
- Menyimpan data dalam bentuk dictionary ke dalam list
- Menangani error jika input nilai bukan angka menggunakan try-except

**Method** `tampilkan()`

- Mengecek apakah ada data mahasiswa
- Jika ada, menampilkan data dalam bentuk tabel yang rapi
- Menampilkan: No, Nama, NIM, dan Nilai
- Menggunakan string formatting untuk membuat tampilan tabel yang terstruktur

**Method** `hapus(nama)`

- Mencari data mahasiswa berdasarkan nama (case-insensitive)
- Jika ditemukan, menghapus data dari list menggunakan del
- Jika tidak ditemukan, menampilkan pesan error
- Menggunakan perulangan dan conditional untuk pencarian

**Method** `ubah(nama)`

- Mencari data mahasiswa berdasarkan nama
- Menampilkan data lama sebagai referensi
- Meminta input data baru (boleh dikosongkan jika tidak ingin mengubah)
- Mengupdate data yang diubah
- Jika tidak ditemukan, menampilkan pesan error
