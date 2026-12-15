import random
import json
import os
def ui():
    print(30*"==")
def n():
    with open("Senjata.json", "r") as file:
        data = json.load(file)
        return data
def stats(w, x):
    dmin = x["power"]["min"]*x["capacity"]
    dmax = x["power"]["max"]*x["capacity"]
    dAv = (dmin+dmax)/2
    ui()
    print("》Statistics Weapon Power/Magazin (Capacity)")
    ui()
    print(f"》Statistics = {w.capitalize()}")
    print(f'》Capacity = {x["capacity"]}')
    print(f'》Min Dmg = {x["power"]["min"]}')
    print(f'》Max Dmg = {x["power"]["max"]}')
    ui()
    print(f"》Total Dmg Min/Magazin = {dmin}")
    print(f"》Total Dmg Max/Magazin = {dmax}")
    print(f"》Total Dmg Average/Magazin = {dAv}")
    ui()
def main():
    files = n()
    inventory = {}
    for gun in files["weapon"]:
        inventory[gun] = files["weapon"][gun]["capacity"]
    state = {}
    for gun in files["weapon"]:
        state[gun] = 0
    total_damage = {}
    for gun in files["weapon"]:
        total_damage[gun] = 0
    while True:
        ui()
        for a in files["weapon"].keys():
            print(f"》{a.capitalize()}")
        ui()
        gun = input("Select Your Gun: ").lower()
        if gun not in files["weapon"].keys():
            ui()
            print("》Senjata Tidak Ditemukan!")
            ui()
            continue
        selected = files["weapon"][gun]
        ui()
        for x, y in selected.items():
            print(f"》{x} : {y}")
        print(f"》Inventori = {inventory[gun]}")
        print(f"》Peluru = {state[gun]}")
        ui()
        while True:
            action = input("Reload/Fire/Change/Stats? ").lower()
            if action == "reload":
                if state[gun] == selected["capacity"]:
                    ui()
                    print("》Kapasitas Penuh!")
                    ui()
                    continue
                if inventory[gun] <= 0:
                    ui()
                    print("》Peluru Habis!")
                    ui()
                    continue
                need_ammo = selected["capacity"] - state[gun]
                available_ammo = min(inventory[gun], need_ammo)
                state[gun] += available_ammo
                inventory[gun] -= available_ammo
                ui()
                print(f"》Inventori = {inventory[gun]}")
                print(f"》Peluru = {state[gun]}")
                ui()
                continue
            elif action == "fire":
                if state[gun] <= 0:
                    ui()
                    print("》Peluru Kosong!")
                    ui()
                    continue
                state[gun] -= 1
                damage = random.randint(selected["power"]["min"], selected["power"]["max"])
                total_damage[gun] += damage
                ui()
                print(f"》Damage = {total_damage[gun]}")
                print(f"》Peluru = {state[gun]}")
                ui()
                continue
            elif action == "change":
                os.system("clear")
                break
            elif action == "stats":
                os.system("clear")
                return gun, selected
            else:
                ui()
                print("》Aksi Tidak Valid!")
                ui()
                continue
y, z = main()
stats(y, z)