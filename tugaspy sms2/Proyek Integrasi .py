# 2. INHERITANCE: Class Laptop
class Laptop(BarangElektronik): # pyright: ignore[reportUndefinedVariable]
    def __init__(self, nama, harga_dasar, stok, processor):
        super().__init__(nama, harga_dasar, stok)
        self.processor = processor

    # 4. POLYMORPHISM: Override Detail & Pajak 10%
    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f" Harga Dasar: Rp {self.get_harga_dasar():,} | Pajak(10%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.10
        return (self.get_harga_dasar() + pajak) * jumlah

# 3. INHERITANCE: Class Smartphone
class Smartphone(BarangElektronik): # pyright: ignore[reportUndefinedVariable]
    def __init__(self, nama, harga_dasar, stok, kamera):
        super().__init__(nama, harga_dasar, stok)
        self.kamera = kamera

    # 4. POLYMORPHISM: Override Detail & Pajak 5%
    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f" Harga Dasar: Rp {self.get_harga_dasar():,} | Pajak(5%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.05
        return (self.get_harga_dasar() + pajak) * jumlah

# --- FUNGSI PROSES TRANSAKSI (Polymorphism Luar Class) ---
def proses_transaksi(daftar_belanja):
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0
    nomor = 1
    
    for item in daftar_belanja:
        barang = item['objek']
        qty = item['jumlah']
        
        barang.tampilkan_detail()
        subtotal = barang.hitung_harga_total(qty)
        print(f" Beli: {qty} unit | Subtotal: Rp {subtotal:,.0f}")
        
        total_tagihan += subtotal
        nomor += 1
        
    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("-" * 40)

# --- ALUR PROGRAM (User Story) ---
print("--- SETUP DATA ---")
# 1. Admin membuat data
laptop1 = Laptop("ROG Zephyrus", 20000000, 0, "Ryzen 9")
hp1 = Smartphone("iPhone 13", 15000000, 0, "12MP")

# 2. Uji Validasi Stok
laptop1.tambah_stok(10)
hp1.tambah_stok(-5) # Mencoba negatif
hp1.tambah_stok(20)

# 3. User membeli (Daftar belanja campuran objek)
keranjang = [
    {'objek': laptop1, 'jumlah': 2},
    {'objek': hp1, 'jumlah': 1}
]

# 4. Output Struk
proses_transaksi(keranjang)