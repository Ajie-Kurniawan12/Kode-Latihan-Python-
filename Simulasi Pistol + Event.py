#Import Library
import os
import random
#Fungsi UI
def ui():
    print(30*"==")
#Fungsi Clear Terminal
def clear():
    os.system("clear")
#Atribut Pistol
def s_01():
    weapon = "Wing Shooter 9mm"
    max = 18
    power = random.randint(88, 100)
    return weapon, max, power
#Event / Round
def event():
    new_ammo = random.randint(0, 2)
    return new_ammo
#Unpacking Atribut Pistol + Event
weapon, max, power = s_01()
peluru_baru = event()
#Main 
def main(name, magazen, damage, bonus):
    total_damage = 0
    isi = 0
    inventori = 18
    while True:
        inventori += bonus
        ui()
        print(f"Senjata = {name}")    
        print(f"Amunisi = {isi}")
        print(f"Inventori = {inventori}")
        print(f"Bonus Amunisi = {bonus}")
        ui()
        action = input("》Reload/Tembak? ").lower()
        if action == "reload":
            if isi == magazen:
                ui()
                print("》Peluru Penuh!")
                ui()
                continue
            elif isi == 0:
                if inventori <= 0:
                    ui()
                    print("》Peluru Habis!")
                    ui()
                    break
                inventori -= magazen
                isi = magazen
                ui()
                print(f"》Amunisi = {isi}")
                print(f"》Inventori = {inventori}")
                ui()
                continue
            elif isi > 0:
                if inventori <= 0:
                    ui()
                    print("》Peluru Habis!")
                    ui()
                    break
                elif inventori < magazen:
                    peluru_diperlukan = magazen - isi
                    peluru_tersedia = min(inventori, peluru_diperlukan)
                    isi += peluru_tersedia
                    inventori -= peluru_tersedia
                    ui()
                    print(f"Amunisi = {isi}")
                    print(f"Inventori = {inventori}")
                    ui()
                    continue
                else:
                    peluru_dibutuhkan = magazen - isi
                    isi = magazen
                    inventori -= peluru_dibutuhkan
                    ui()       
                    print(f"》Amunisi = {isi}")    
                    print(f"》Inventori = {inventori}")  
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
main(weapon, max, power, peluru_baru)