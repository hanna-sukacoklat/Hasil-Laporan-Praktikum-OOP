#6 Analisis 6: Membuat Class Baru dengan Inheritance dari Class Hero

# Parent Class
class Hero:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")

# Child Class 1
class Mage(Hero):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")

# Child Class 2
class Archer(Hero):
    # Jika diubah namanya, polimorfisme akan gagal memanggil fungsi khusus ini
    def serang(self): 
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")

# Child Class 3
class Fighter(Hero):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")

# --- TUGAS ANALISIS 6: Menambah Class Healer ---
class Healer(Hero):
    def serang(self):
        print(f"{self.nama} (Healer) tidak menyerang, tapi menyembuhkan teman!")

# -- Penerapan Polymorphism --
# List ini sekarang berisi berbagai tipe hero yang berbeda
pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Mage("Gord"),
    Healer("Estes") # Menambahkan Healer ke dalam pasukan
]

print("--- PERANG DIMULAI ---")

# Satu perintah loop, tapi respon berbeda-beda (Polymorphism)
# Perhatikan: Kita tidak perlu mengubah bagian ini meski Healer ditambahkan
for pahlawan in pasukan:
    pahlawan.serang()
    
print("--- PERANG SELESAI ---")