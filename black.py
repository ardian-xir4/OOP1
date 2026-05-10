from abc import ABC, abstractmethod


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




class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        super().__init__(name, hp, attack_power)     
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.hp} | Mana: {self.mana}")

    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)  
            print(f"{self.name} gagal skill! Mana tidak cukup.")



class HeroAman:
    def __init__(self, nama, hp_awal):
        self.nama = nama
        self.__hp = hp_awal  
    def get_hp(self):
        return self.__hp

    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")




class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass

class HeroUnit(GameUnit):
    def __init__(self, nama):
        self.nama = nama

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




class HeroBase:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")

class MagePoly(HeroBase):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")

class Archer(HeroBase):
    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")

class Fighter(HeroBase):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")

class Healer(HeroBase):  
    def serang(self):
        print(f"{self.nama} tidak menyerang, tapi menyembuhkan teman!")




print("=" * 50)
print("LATIHAN 1 — Info Hero")
print("=" * 50)
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)
hero1.info()
hero2.info()

print("\n" + "=" * 50)
print("LATIHAN 2 — Saling Serang")
print("=" * 50)
print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)
hero2.serang(hero1)

print("\n" + "=" * 50)
print("LATIHAN 3 — Inheritance (Mage)")
print("=" * 50)
print("\n--- Update Class Hero ---")
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)
eudora.info()
eudora.serang(balmond)
eudora.skill_fireball(balmond)

print("\n" + "=" * 50)
print("LATIHAN 4 — Encapsulation")
print("=" * 50)
hero_aman = HeroAman("Layla", 100)
hero_aman.set_hp(-50)
print(f"HP setelah set -50: {hero_aman.get_hp()}")
hero_aman.set_hp(9999)
print(f"HP setelah set 9999: {hero_aman.get_hp()}")
hero_aman.diserang(30)


print(f"Akses via name mangling: {hero_aman._HeroAman__hp}")

print("\n" + "=" * 50)
print("LATIHAN 5 — Abstraction & Interface")
print("=" * 50)
h = HeroUnit("Alucard")
m = Monster("Serigala")
h.info()
m.info()
h.serang("Serigala")
m.serang("Alucard")

print("\n" + "=" * 50)
print("LATIHAN 6 — Polymorphism")
print("=" * 50)
pasukan = [
    MagePoly("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    MagePoly("Gord"),
    Healer("Rafaela")
]

print("--- PERANG DIMULAI ---")
for pahlawan in pasukan:
    pahlawan.serang()