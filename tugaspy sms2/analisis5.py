#5 Analisis 5: Menambahkan Validasi pada Setter HP

from abc import ABC, abstractmethod

# 1. Interface / Abstract Class (Blueprint Utama)
class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass

# 2. Implementasi pada Class Konkret
class Hero(GameUnit):
    def __init__(self, nama):
        self.nama = nama

    # WAJIB diimplementasikan (Kalau dihapus akan Error)
    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")

class Monster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")

# -- Uji Coba --
try:
    # unit = GameUnit() # Ini akan menyebabkan error jika diaktifkan
    
    h = Hero("Alucard")
    m = Monster("Serigala")

    print("--- Status Karakter ---")
    h.info()
    m.info()

    print("\n--- Aksi Karakter ---")
    h.serang("Serigala")
    m.serang("Alucard")

except TypeError as e:
    print(f"Terjadi Error: {e}")