#4 Analisis 4: Menambahkan Method Heal pada Class Hero

class Hero:
    def __init__(self, nama, hp_awal):
        self.nama = nama
        # Enkapsulasi: HP bersifat Private
        self.__hp = hp_awal

    # GETTER: Cara resmi melihat HP
    def get_hp(self):
        return self.__hp

    # SETTER: Cara resmi mengubah HP (Sesuai Analisis 4.2: Tanpa Validasi)
    def set_hp(self, nilai_baru):
        # Sengaja dihapus if/elif-nya untuk melihat efeknya
        self.__hp = nilai_baru

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")

# -- Uji Coba --
hero1 = Hero("Layla", 100)

# Uji Validasi (Analisis 4.2)
hero1.set_hp(-100) 
print(f"HP setelah set_hp(-100): {hero1.get_hp()}") # Akan muncul -100

# Uji Percobaan Hacking (Analisis 4.1)
# Mengakses lewat Name Mangling
print(f"Mencoba akses paksa: {hero1._Hero__hp}")
