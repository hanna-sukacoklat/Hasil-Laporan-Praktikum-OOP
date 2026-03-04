#3 Analisis 3: Menambahkan Method Heal pada Class Hero

class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")

# --- Class Mage adalah anak dari class Hero ---
class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        # Memanggil constructor milik Parent (Hero) agar name, hp, power terdaftar
        super().__init__(name, hp, attack_power) 
        self.mana = mana

    def info(self):
        # Override method info untuk menampilkan Mana
        print(f"{self.name} [Mage] | HP: {self.hp} | Mana: {self.mana}")

    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            # Fireball memberikan damage 2x lipat
            lawan.diserang(self.attack_power * 2) 
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")

# -- Main Program Baru --
print("--- Update Class Hero ---")
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond)      # Serangan biasa (warisan dari Hero)
eudora.skill_fireball(balmond) # Skill khusus Mage (Damage: $30 \times 2 = 60$)

print("\n--- Status Akhir ---")
balmond.info()