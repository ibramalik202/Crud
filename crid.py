# List kosong untuk menyimpan data buronan
data_buronan = []

# Tambah data buronan
def tambah():
    print("\n--- Tambah Buronan ---")
    nama = input("Nama: ")
    kejahatan = input("Kejahatan: ")
    status = input("Status (Dikejar/Sudah Ditangkap): ")
    
    data_baru = {"id": len(data_buronan) + 1, "nama": nama, "kejahatan": kejahatan, "status": status}
    
    data_buronan.append(data_baru)
    print("Data berhasil disimpan!")

# Lihat data buronan
def lihat():
    print("\n--- Daftar Buronan ---")
    if not data_buronan:
        print("Belum ada data.")
        return
    
    for item in data_buronan:
        print(f"ID: {item['id']} | Nama: {item['nama']} | Kejahatan: {item['kejahatan']} | Status: {item['status']}")

# Ubah data buronan
def ubah():
    print("\n--- Ubah Data ---")
    cari_id = int(input("Masukkan ID yang mau diubah: "))
    
    for item in data_buronan:
        if item['id'] == cari_id:
            print(f"Data ditemukan: {item['nama']}")
            item['nama'] = input("Ganti nama (kosongkan jika tidak): ") or item['nama']
            item['kejahatan'] = input("Ganti kejahatan (kosongkan jika tidak): ") or item['kejahatan']
            item['status'] = input("Ganti status (kosongkan jika tidak): ") or item['status']
            print("Data berhasil diubah!")
            return
    print("ID tidak ditemukan.")

# Hapus data buronan
def hapus():
    print("\n--- Hapus Data ---")
    cari_id = int(input("Masukkan ID yang mau dihapus: "))
    
    for i, item in enumerate(data_buronan):
        if item['id'] == cari_id:
            del data_buronan[i]
            print("Data berhasil dihapus!")
            return
    print("ID tidak ditemukan.")

# Menu utama
while True:
    print("\n=== SISTEM BURONAN ===")
    print("1. Tambah")
    print("2. Lihat")
    print("3. Ubah")
    print("4. Hapus")
    print("5. Keluar")
    
    pilih = input("Pilih menu: ")
    
    if pilih == '1':
        tambah()
    elif pilih == '2':
        lihat()
    elif pilih == '3':
        ubah()
    elif pilih == '4':
        hapus()
    elif pilih == '5':
        print("Keluar.")
        break
    else:
        print("Pilih 1-5 saja.")