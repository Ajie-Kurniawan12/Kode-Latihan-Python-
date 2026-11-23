#Latihan Zip() Pada Python
hero = ["Aamon", "Hirara", "Ling"]
senjata = ["Shards", "Kipas", "Pedang"]
senjata_hero = zip(hero, senjata)
for h, s in senjata_hero:
    print(h,"Bertarung Menggunakan",s)
