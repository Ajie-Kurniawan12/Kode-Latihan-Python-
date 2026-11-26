import os
def border_file(file):
    file.write(17*"=="+"\n")
def border():
    print(30*"==")
def menu():
    print("=================== List Belajar Coding ===================")
    print()
    tugas = ["1. Belajar Python","2. Praktek Coding","3. Belajar HTML","4. Baca Konsep Baru","5. Proyek Coding"]
    for x in tugas:
        print(f"{x} [  ]")
    border()
    print("》Pilih 0 Jika Input Tugas Sudah Selesai!")
    border()
    data_tugas = []
    while True:
        angka_tugas = [0,1,2,3,4,5]
        try:
            tugas_selesai = int(input("》Pilih Tugas Yang Selesai Sesuai Nomor (0/1/2/3/4/5) : "))
            if tugas_selesai in angka_tugas:
                if tugas_selesai == 1:
                    data_tugas.append(tugas[0])
                elif tugas_selesai == 2:
                    data_tugas.append(tugas[1])
                elif tugas_selesai == 3:
                    data_tugas.append(tugas[2])  
                elif tugas_selesai == 4:
                    data_tugas.append(tugas[3]) 
                elif tugas_selesai == 5:
                    data_tugas.append(tugas[4])  
                elif tugas_selesai == 0:
                    print()
                    border()
                    for y in data_tugas:
                        print(f"{y} [ Done ]")
                    border()
                    break
            else:
                border()
                print("》Input Tidak Valid Pilih Angka 0-5!")
                border()
        except ValueError:
            border()
            print("》Masukkan Angka!")
            border()
    return data_tugas
#Fungsi Waktu
def time():
    border()
    while True:
        try:
            tanggal = int(input("》Masukkan Tanggal : "))
            bulan = int(input("》Masukkan Bulan (Dalam Angka) : "))
            tahun = int(input("》Masukkan Tahun : "))
        except ValueError:
            os.system("clear")
            border()
            print("》Input Tidak Valid!")
            border()
            continue
        list_hari = ["senin","selasa","rabu","kamis","jumat","sabtu","minggu"]
        hari = input("》Masukkan Hari : ").lower()
        if hari in list_hari:
            border()
            print(f"{hari.capitalize()}, {tanggal}/{bulan}/{tahun}")
            border()
            break
        else:
            os.system("clear")
            border()
            print("》Input Hari Tidak Valid!")
            border()
    return hari,tanggal,bulan,tahun
#Memanggil Fungsi Dengan Keempat Variabel Penerima Nilai Return
data = menu()
hari,tanggal,bulan,tahun = time()
def tulis(hari,tanggal,bulan,tahun):
    file = open(f"{hari.capitalize()}, {tanggal}-{bulan}-{tahun}.txt", "w")
    border_file(file)
    file.write(f"{hari.capitalize()}, {tanggal}/{bulan}/{tahun}\n")
    border_file(file)
    file.write("\n")
    file.write("=========== Tugas Selesai ===========\n\n")
    for z in data:
        file.write(f"{z} [ Done ]\n")
    border_file(file)
    file.close()
    print(os.getcwd())
tulis(hari,tanggal,bulan,tahun)