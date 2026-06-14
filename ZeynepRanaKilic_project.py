import time
import os


agac = [
    "    o    ",
    "   ooo   ",
    "  ooooo  ",
    " ooooooo ",
    "    |    "
]


for satir in agac:
    print(satir)


kelime = input("Sihirli kelimeyi giriniz: ")
sayi = int(input("Bir sayı giriniz: "))


asal = True
if sayi <= 1:
    asal = False
else:
    for i in range(2, sayi):
        if sayi % i == 0:
            asal = False
            break


fibonacci = False
a = 0
b = 1
while b <= sayi:
    if b == sayi:
        fibonacci = True
        break
    a, b = b, a + b


temizle = "cls" if os.name == "nt" else "clear"


if asal:
    for _ in range(3):
        os.system(temizle)
        for satir in agac:
            print(satir.replace("o", "*"))
        time.sleep(0.5)

        os.system(temizle)
        for satir in agac:
            print(satir)
        time.sleep(0.5)


elif fibonacci:
    yeni_agac = agac[:]
    for i in range(len(yeni_agac)):
        os.system(temizle)
        yeni_agac[i] = yeni_agac[i].replace("o", "*")
        for satir in yeni_agac:
            print(satir)
        time.sleep(0.4)


else:
    yeni_agac = agac[:]
    for i in range(len(yeni_agac)-1, -1, -1):
        os.system(temizle)
        yeni_agac[i] = yeni_agac[i].replace("o", "*")
        for satir in yeni_agac:
            print(satir)
        time.sleep(0.4)
