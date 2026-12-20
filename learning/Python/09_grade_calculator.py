nilai = []

for i in range(5):
    angka = float(input(f"Masukan nilai ke-{i+1}: "))
    nilai.append(angka)

rata_rata = sum(nilai) / len(nilai)

print("\n=== HASIL NILAI ===")
print("Daftar nilai:", nilai)
print("Total nilai:", sum(nilai))
print("Nilai tertinggi:", max(nilai))
print("Nilai terendah:", min(nilai))