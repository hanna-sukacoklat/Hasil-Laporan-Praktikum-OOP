#1 Analisis 1: Membuat Class Hero dan Mengubah Atributnya

class Hero:
    # Constructor: Dijalankan saat Hero baru dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name          # Nama Hero
        self.hp = hp              # Nyawa (Health Point)
        self.attack_power = attack_power  # Kekuatan Serangan

    # Method untuk menampilkan info hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

# -- Main Program --
# Membuat Object (Instansiasi)
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

# Tugas Analisis 1: Mengubah HP hero1 menjadi 500
hero1.hp = 500 

# Menampilkan hasil perubahan
print(f"HP terbaru {hero1.name}: {hero1.hp}")

# Memanggil Method Info untuk melihat semua data
hero1.info()
hero2.info()