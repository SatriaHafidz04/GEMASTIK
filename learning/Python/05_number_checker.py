print("=== NUMBER CHECKER ===")

angka = int(input("Masukkan angka:"))

while angka != 0:
    if angka > 0:
        print("Bilangan Positif")
    else:
        print("Bilangan Negatif")

    angka = int(input("Masukkan angka lagi (0 untuk berhenti):"))

print("Program Selesai")