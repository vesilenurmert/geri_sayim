import time

print("Geri Sayım Sayacı")
saniye = int(input("Kaç saniye geri saymak istiyorsunuz? "))

for i in range(saniye, 0, -1):
    print(i)
    time.sleep(1)

print("Zaman doldu!")   