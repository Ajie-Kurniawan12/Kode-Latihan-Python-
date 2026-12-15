#Import Library
import random
#Fungsi UI
def ui():
    print(30*"==")
#Atribut Pistol
def s_01():
    weapon = "Wing Shooter 9mm"
    maks = 18
    power = random.randint(88, 100)
    return weapon, maks, power
#Unpacking Atribut Pistol
weapon, maks, power = s_01()
#Main 
def main(name, magazen, damage):
    total_damage = 0
    isi = 0
    inventori = 30
    ui()
    print(f"Senjata = {name}")    
    print(f"Amunisi = {isi}")
    print(f"Inventori = {inventori}")
    ui()
    while True:
        action = input("》Reload/Tembak? ").lower()
        if action == "reload":
            if isi == magazen:
                ui()
                print("》Peluru Penuh!")
                ui()
                continue
            if inventori <= 0:
                ui()
                print("》Peluru Habis!")
                ui()
                break
            peluru_diperlukan = magazen - isi
            peluru_tersedia = min(inventori, peluru_diperlukan)
            isi += peluru_tersedia
            inventori -= peluru_tersedia
            ui()
            print(f"Amunisi = {isi}")
            print(f"Inventori = {inventori}")
            ui()
            continue
        elif action == "tembak":
            if isi == 0:
                ui()
                print("》Peluru Kosong!")
                ui()
                continue
            isi -= 1
            total_damage += damage
            ui()
            print(f"》Amunisi = {isi}")
            print(f"》Damage = {total_damage}")
            ui()
            continue
        else:
            ui()
            print("》Tindakan Tidak Valid!")
            ui()
            continue
#Memanggil Main
main(weapon, maks, power)