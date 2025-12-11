import getpass

Daftar_harga= {
    "M001":{"Nama": "Ayam bakar", "Harga":20000},
    "M002":{"Nama": "Soto"      , "Harga":16000},
    "M003":{"Nama": "Nasi bakar", "Harga":12000},
    "M004":{"Nama": "Mie goreng", "Harga":13000},
    "M005":{"Nama": "Pecel ayam", "Harga":15000},
}

print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
print("            WARUNG MAKAN            ")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("|Kode | Jenis Makanan | Harga|")
print("------------------------------------")
for kode, data in Daftar_harga.items():
    print(f"|{kode}    | {data['Nama']:<10} | Rp. {data['Harga']} |")
print("====================================")

while True :
    kode_produk=input("Masukan kode Harga :").upper()
    if kode_produk in Daftar_harga:
        break
    print("Kode potongan tidak valid. Coba lagi")

jenis_makanan= Daftar_harga[kode_produk]["Nama"]
harga_satuan= Daftar_harga [kode_produk]["Harga"]

while True:
    try:
        banyak_beli = int(input(f"Masukkan Banyak Beli untuk {jenis_makanan}: "))
        if banyak_beli > 0:
            break
        print("Banyak beli harus lebih dari nol.")
    except ValueError:
        print("Input banyak beli harus berupa angka. Coba lagi.")

PAJAK_PERSEN = 0.10
DISKON_DEBIT_PERSEN = 0.10 
Diskon_pembelian_lebih_dari_10= 0.10

sub_total = harga_satuan * banyak_beli
pajak = sub_total * PAJAK_PERSEN
total_bayar_awal = sub_total + pajak 
total_bayar_akhir = total_bayar_awal
jumlah_diskon_debit = 0 
DISKON_QTY_PERSEN = 0.10
diskon_qty_nilai = 0.0  
jumlah_diskon_debit = 0.0

if banyak_beli > 10:
    diskon_qty_nilai = total_bayar_awal * DISKON_QTY_PERSEN 
    total_bayar_akhir -= diskon_qty_nilai 
    total_bayar_awal += diskon_qty_nilai
print(f" Diskon Kuantitas 10% diterapkan: Rp{int(diskon_qty_nilai):,}")

while True:
    metode_pembayaran = input("Pembayaran Menggunakan Apa (Cash/Debit)? ").upper()

    if metode_pembayaran == 'CASH':
        total_bayar_akhir = total_bayar_awal
        print(" Pembayaran Tunai dipilih. Tidak ada potongan tambahan.")
        break 
        
    elif metode_pembayaran == 'DEBIT':
        print("\n=== VALIDASI KARTU DEBIT ===")

        nomor_kartu_valid = False
        while not nomor_kartu_valid:
            try:
                nomor_kartu = input("Masukkan Nomor Kartu (wajib 16 digit): ")
                if len(nomor_kartu) != 16 or not nomor_kartu.isdigit():
                    raise ValueError("Nomor kartu harus terdiri dari TEPAT 16 digit angka.")
                nomor_kartu_valid = True
                print("Nomor Kartu terkonfirmasi.")
            except ValueError as e:
                print(f"KOREKSI: {e}. Silakan coba lagi.")

        try:
            getpass.getpass("Masukkan PIN/Password (Otorisasi): ")
        except Exception:
            input("Masukkan PIN/Password (Otorisasi): ") 

        print(" Pembayaran DIOTORISASI.")
        
        diskon_debit_nilai = total_bayar_akhir * DISKON_DEBIT_PERSEN 
        total_bayar_akhir -= diskon_debit_nilai 
        
        print(f"Diskon Debit 10% (Rp{int(diskon_debit_nilai):,}) diterapkan.")
        break
    else:
        print('Pilihan tidak valid.silahkan masukan Cash atau Debit.')

print("\n==========================================")
print("             STRUK PEMBELIAN              ")
print("==========================================")
print(f"Jenis Potong       : {jenis_makanan}")
print(f"Harga Satuan       : Rp. {harga_satuan:,}")
print(f"Banyak Beli        : {banyak_beli}")
print("------------------------------------------")
print(f"Sub Total          : Rp. {int(sub_total):,}")
print(f"Pajak (10%)        : Rp. {int(pajak):,}")
print(f"Diskon Kuantitas   : - Rp. {int(diskon_qty_nilai):,}") 
print("------------------------------------------")
print(f"Total Pembayaran Akhir : Rp. {int(total_bayar_akhir):,}")
print("==========================================") 