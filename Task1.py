nama_barang = input("Masukkan nama barang: ")
harga_satuan = float(input("Masukkan harga satuan barang: "))
jumlah_beli = int(input("Masukkan jumlah barang yang dibeli: "))
presentase_diskon = float(input("Masukkan persentase diskon (misal 10 untuk 10%): "))
pajak = 0.11 #pajak 11%

print("\n--- Struk Pembelian ---")
total_harga = harga_satuan * jumlah_beli
diskon = total_harga * (presentase_diskon / 100)
harga_setelah_diskon = total_harga - diskon
pajak_dibayar = harga_setelah_diskon * pajak
total_bayar = harga_setelah_diskon + pajak_dibayar

print(f"Nama Barang       : {nama_barang}")
print(f"Harga Satuan     : Rp {harga_satuan}")
print(f"Jumlah Beli      : {jumlah_beli}")
print(f"Total Harga      : Rp {total_harga}")
print(f"Diskon ({presentase_diskon}%) : Rp {diskon}")
print(f"Harga Setelah Diskon : Rp {harga_setelah_diskon}")
print(f"Pajak (11%)      : Rp {pajak_dibayar}")
print(f"Total Bayar      : Rp {total_bayar}")
print("\n-----------------------")