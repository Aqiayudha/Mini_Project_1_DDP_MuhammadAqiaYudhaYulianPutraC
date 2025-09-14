print("=" *50)
print("NAMA: MUHAMMAD AQIA YUDHA YULIAN PUTRA")
print("NIM: 2509116105")
print("KELAS: C 2025")
print("TUGAS: MINPRO 1")
print("=" *50)

print()
print()

# Sistem informasi manajemen kos
penghuni = [] #list penghuni kos
kamar = [] #list kamar
pembayaran = [] #list pembayaran

# Tanya apa yang ingin dilakukan
tipe = input("Apakah Anda ingin tambah atau lihat? (tambah/lihat): ")

print()

if tipe == "tambah":
    # Tanya ingin tambah apa
    jenis = input("Apakah Anda ingin tambah penghuni atau tambah kamar? (penghuni/kamar): ")
    
    if jenis == "penghuni":
        # Input data penghuni
        nama = input("Nama penghuni: ")
        kamar_no = input("Nomor kamar: ")
        kontak = input("Nomor HP: ")
        
        # Tambah ke list
        penghuni.append([nama, kamar_no, kontak])
        print("Penghuni berhasil ditambahkan!")
        print("Data penghuni:", penghuni)
        
    elif jenis == "kamar":
        # Input data kamar
        nomor = input("Nomor kamar: ")
        status = input("Status kamar (kosong/terisi): ")
        
        # Tambah ke list
        kamar.append([nomor, status])
        print("Kamar berhasil ditambahkan!")
        print("Data kamar:", kamar)
        
    else:
        print("Pilihan tidak valid!")

elif tipe == "lihat":
    # Tanya mau lihat apa
    jenis = input("Apakah Anda ingin lihat penghuni atau lihat kamar? (penghuni/kamar): ")
    
    if jenis == "penghuni":
        # Cek apakah ada data penghuni dengan cara manual
        if penghuni == []:  # Jika list kosong
            print("Belum ada data penghuni.")
        else:
            print("Data Penghuni:")
            # Tampilkan data
            print(f"1. Nama: {penghuni[0][0]}, Kamar: {penghuni[0][1]}, Kontak: {penghuni[0][2]}")
            
    elif jenis == "kamar":
        # Cek apakah ada data kamar dengan cara manual
        if kamar == []:  # Jika list kosong
            print("Belum ada data kamar.")
        else:
            print("Data Kamar:")
            # Tampilkan data 
            print(f"1. Kamar: {kamar[0][0]}, Status: {kamar[0][1]}")
            
    else:
        print("Pilihan tidak valid!")

else:
    print("Pilihan tidak valid! Silakan pilih 'tambah' atau 'lihat'.")