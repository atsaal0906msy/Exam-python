
import os 


def hitung_rata(nilai):
    if len(nilai) == 0: 
            return 0 
    else:
        return sum(nilai) / len(nilai)


def tentukan_grade(rata): 
    if rata >= 85:
        return "A+"
    elif rata >= 75:
        return "B"
    elif rata >= 65:
        return "C"
    elif rata >= 50:
        return "D"
    else:
        return "E"


def muat_data(): 
    data = {} 
    if os.path.exists("database_siswa.txt"): 
        with open("database_siswa.txt", "r") as file:
            for baris in file: 
                baris = baris.strip() 
                if baris:  
                    nis, nama, nilai_str = baris.split(",", 2) 
                    nilai = [int(x) for x in nilai_str.split(";") if x] 
                    data[nis] = {"nama": nama, "nilai": nilai}
    return data 
def simpan_data(data): 
    with open("database_siswa.txt", "w") as file: 
        for nis, info in data.items(): 
            nilai_str = ";".join(str(n) for n in info["nilai"])
                                                            
            file.write(f"{nis},{info['nama']},{nilai_str}\n") 
    print("Data berhasil disimpan. Program berakhir.") 


def lihat_daftar_siswa(data): 
    if not data: # jika data kosong
        print("Belum ada data siswa.") 
    else:
        for nis, info in data.items(): 
            print(f"{nis}: {info['nama']}") 

def lihat_detail_siswa(data):
    nis = input("Masukkan NIS: ").strip() 
    if nis not in data:
        print(" NIS tidak ditemukan.")
        return 
    info = data[nis] 
    print(f"NIS   : {nis}") 
    print(f"Nama  : {info['nama']}") 
    print(f"Nilai : {info['nilai'] if info['nilai'] else 'Belum ada nilai'}") 
    
    rata = hitung_rata(info["nilai"])
    if info["nilai"]:                 
        print(f"Rata-rata        : {rata:.2f}") 
        print(f"Nilai Tertinggi  : {max(info['nilai'])}") 
        print(f"Nilai Terendah   : {min(info['nilai'])}") 
    else:                
        print("Rata-rata : 0.00")    
        print("Nilai Tertinggi/Terendah: -")  

    print(f"Grade : {tentukan_grade(rata)}") 

def tambah_siswa_baru(data): 
    nis = input("Masukkan NIS baru: ").strip()
    if nis in data: 
        print(" NIS sudah ada.")
        return 
    nama = input("Masukkan Nama Lengkap: ").strip()
    data[nis] = {"nama": nama, "nilai": []}  
    print(" Siswa baru berhasil ditambahkan.")

def tambah_nilai_siswa(data):
    nis = input("Masukkan NIS: ").strip()
    if nis not in data:
        print(" NIS tidak ditemukan.")
        return 

    try:
        nilai = int(input("Masukkan nilai baru: "))
        data[nis]["nilai"].append(nilai) 
        print(" Nilai berhasil ditambahkan.")
    except ValueError: 
        print(" Input nilai harus berupa angka.")

def main(): 
    data_siswa = muat_data() 

    while True: 
        print("\n--- Sistem Informasi Siswa ---")
        print("1. Lihat Daftar Siswa")
        print("2. Lihat Detail Siswa") 
        print("3. Tambah Siswa Baru") 
        print("4. Tambah Nilai Siswa") 
        print("5. Hapus Siswa") 
        print("6. Simpan & Keluar")  
        print("------------------------------")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1": 
            lihat_daftar_siswa(data_siswa) 
        elif pilihan == "2":
            lihat_detail_siswa(data_siswa) 
            tambah_siswa_baru(data_siswa) 
            tambah_nilai_siswa(data_siswa) 
        elif pilihan == "5":
            nis = input("Masukkan NIS siswa yang akan di hapus: ").strip() 
            if nis in data_siswa:
                konfirmasi = input(f"Apakah Anda yakin ingin menghapus siswa dengan NIS {nis}? (y/n): ").strip().lower()
                if konfirmasi == 'y':
                    del data_siswa[nis] 
                    print(" Siswa berhasil dihapus.")
                else:
                    print("Penghapusan dibatalkan.")
            else:
                print("NIS tidak ditemukan.")
                
        elif pilihan == "6":
            simpan_data(data_siswa) 
            break
        else:
            print("Pilihan tidak valid. Coba lagi.") 

main() 