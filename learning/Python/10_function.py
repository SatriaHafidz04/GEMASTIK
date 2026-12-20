# FUNCTION

def sapa():
    print("Halo, selamat datang!")
    print("Selamat belajar Python!")

# FUNCTION DENGAN PARAMETER

def sapa(nama):
    print("Halo, ", nama)
    print("Selamat belajar Python!")

sapa("Satria")
sapa("Lutfian")
sapa("Hafid")

# FUNCTION DENGAN RETURN

def tambah(a, b):
    hasil = a + b
    return hasil

total = tambah(10, 20)
print(total)

# HITUNG LUAS PERSEGI

def luas_persegi(sisi):
    luas = sisi * sisi
    return luas

luas = luas_persegi(5)
print(luas)