import random
from main import kelimeler, adamlar

kelime = random.choice(kelimeler)
tahmin_edilen_harfler = []
yanlis_sayisi = 0
max_hak = len(adamlar) - 1


while yanlis_sayisi < max_hak:
    print(adamlar[yanlis_sayisi])

    gorunen_kelime = ""
    for harf in kelime:
        if harf in tahmin_edilen_harfler:
            gorunen_kelime += harf + " "
        else:
            gorunen_kelime += "_ "

    print("Kelime:", gorunen_kelime)
    print("İpucu: Bu bir hayvan!")

    if "_" not in gorunen_kelime:
        print(" Tebrikler! Kazandın ")
        break

    tahmin = input("Bir harf gir: ").lower()

    if len(tahmin) != 1 or not tahmin.isalpha():
        print("Tek bir harf gir!\n")
        continue

    if tahmin in tahmin_edilen_harfler:
        print("Bu harfi zaten denedin!\n")
        continue

    tahmin_edilen_harfler.append(tahmin)

    if tahmin not in kelime:
        yanlis_sayisi += 1
        print("❌ Yanlış tahmin!\n")
    else:
        print("✔ Doğru tahmin!\n")

if yanlis_sayisi == max_hak:
    print(adamlar[yanlis_sayisi])
    print("Oyun bitti! Kelime:", kelime)
