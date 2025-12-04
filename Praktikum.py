class DaftarNilaiMahasiswa:
    """Class untuk mengelola daftar nilai mahasiswa"""

    def __init__(self):
        # Inisialisasi dengan data awal
        self.data_mahasiswa = [
            {
                'nama': 'Budi Santoso',
                'nim': '12345001',
                'nilai': 85
            },
            {
                'nama': 'Ratna Sari',
                'nim': '12345002',
                'nilai': 78
            },
            {
                'nama': 'Dika Pratama',
                'nim': '12345003',
                'nilai': 92
            },
            {
                'nama': 'Siti Aminah',
                'nim': '12345004',
                'nilai': 75
            }
        ]

    def tambah(self):
        """Method untuk menambah data mahasiswa"""
        print("\n=== TAMBAH DATA MAHASISWA ===")
        nama = input("Masukkan Nama: ")
        nim = input("Masukkan NIM: ")

        try:
            nilai = int(input("Nilai: "))

            # Simpan data ke list
            mahasiswa = {
                'nama': nama,
                'nim': nim,
                'nilai': nilai
            }

            self.data_mahasiswa.append(mahasiswa)
            print(f"\nData {nama} berhasil ditambahkan!")

        except ValueError:
            print("\nError: Nilai harus berupa angka!")

    def tampilkan(self):
        """Method untuk menampilkan semua data mahasiswa"""
        if not self.data_mahasiswa:
            print("\n=== DAFTAR NILAI MAHASISWA ===")
            print("Belum ada data mahasiswa.")
            return

        print("\n" + "=" * 60)
        print("            DAFTAR NILAI MAHASISWA")
        print("=" * 60)
        print(f"{'No':<5}{'Nama':<25}{'NIM':<15}{'Nilai':<10}")
        print("-" * 60)

        for i, mhs in enumerate(self.data_mahasiswa, 1):
            print(f"{i:<5}{mhs['nama']:<25}{mhs['nim']:<15}{mhs['nilai']:<10}")

        print("=" * 60)

    def hapus(self, nama):
        """Method untuk menghapus data berdasarkan nama"""
        for i, mhs in enumerate(self.data_mahasiswa):
            if mhs['nama'].lower() == nama.lower():
                del self.data_mahasiswa[i]
                print(f"\nData {nama} berhasil dihapus!")
                return

        print(f"\nData dengan nama {nama} tidak ditemukan!")

    def ubah(self, nama):
        """Method untuk mengubah data berdasarkan nama"""
        for mhs in self.data_mahasiswa:
            if mhs['nama'].lower() == nama.lower():
                print(f"\n=== UBAH DATA {nama.upper()} ===")
                print("Kosongkan jika tidak ingin mengubah")

                # Input data baru
                nama_baru = input(f"Nama [{mhs['nama']}]: ")
                nim_baru = input(f"NIM [{mhs['nim']}]: ")
                nilai_baru = input(f"Nilai [{mhs['nilai']}]: ")

                # Update jika ada perubahan
                if nama_baru:
                    mhs['nama'] = nama_baru
                if nim_baru:
                    mhs['nim'] = nim_baru
                if nilai_baru:
                    mhs['nilai'] = int(nilai_baru)

                print(f"\nData berhasil diubah!")
                return

        print(f"\nData dengan nama {nama} tidak ditemukan!")


# ===== PROGRAM UTAMA =====
def main():
    daftar = DaftarNilaiMahasiswa()

    while True:
        print("\n" + "=" * 40)
        print("   PROGRAM DAFTAR NILAI MAHASISWA")
        print("=" * 40)
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Hapus Data")
        print("4. Ubah Data")
        print("5. Keluar")
        print("=" * 40)

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            daftar.tambah()
        elif pilihan == '2':
            daftar.tampilkan()
        elif pilihan == '3':
            nama = input("\nMasukkan nama yang akan dihapus: ")
            daftar.hapus(nama)
        elif pilihan == '4':
            nama = input("\nMasukkan nama yang akan diubah: ")
            daftar.ubah(nama)
        elif pilihan == '5':
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("\nPilihan tidak valid!")


if __name__ == "__main__":
    main()