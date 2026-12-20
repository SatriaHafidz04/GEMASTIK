print("=== KALKULATOE INTERAKTIF ===")

while True:
    print("\nPilih operasi:")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "5":
        print("Terima kasih telah menggunakan kalkulator interaktif!")
        break

    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukan angka kedua: "))

    if pilihan =="1":
        print("Hasil:", angka1 + angka2)
    elif pilihan == "2":
        print("Hasil:", angka1 - angka2)
    elif pilihan == "3":
        print("Hasil:", angka1 * angka2)
    elif pilihan == "4":
        if angka2 != 0:
            print("Hasil:", angka1 / angka2)
        else:
            print("Error: Pembagian dengan nol tidak diperbolehkan.")

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")