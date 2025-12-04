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

## Contoh Output:

<img width="559" height="380" alt="Hasil_P1" src="https://github.com/user-attachments/assets/3c88fe77-9bfd-4a95-95a3-fd6fd022c74c" />

<img width="1414" height="828" alt="Hasil_P2" src="https://github.com/user-attachments/assets/fb10aedd-d1f0-4a41-8816-cca2cf34aacd" />

<img width="593" height="304" alt="Hasil_P3" src="https://github.com/user-attachments/assets/f1be5828-600e-48aa-b3bf-d92bbac2071d" />

<img width="593" height="396" alt="Hasil_P4" src="https://github.com/user-attachments/assets/baa77092-e12d-4d04-987e-89eaf020b6ef" />


## Konsep OOP yang Digunakan

1. Encapsulation: Data dan method dibungkus dalam satu class
   
3. Abstraction: User tidak perlu tahu detail implementasi internal
   
5. Data Hiding: Data mahasiswa disimpan dalam atribut class
