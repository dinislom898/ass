
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))

if a > b:
    print(a, "soni katta")
elif b > a:
    print(b, "soni katta")
else:
    print("Ikkalasi teng")

yosh = int(input("Yoshingizni kiriting: "))

if yosh >= 18:
    print("Balog‘at yoshiga yetgansiz")
else:
    print("Balog‘at yoshiga yetmagansiz")

x = int(input("sonni kiriting: "))
n = int(input("sonni kiriting: "))

if x > 0:
    if n > 0:
        print(True)
    else:
        print(False)
else:
    print(False)

ism = input("Ismingizni kiriting: ")
yosh2 = int(input("Yoshingizni kiriting: "))

if ism == "Dinislom":
    if yosh2 > 18:
        print("Xush kelibsiz, Dinislom")


s1 = int(input("1-sonni kiriting: "))
s2 = int(input("2-sonni kiriting: "))
s3 = int(input("3-sonni kiriting: "))

print("O‘rtacha qiymat:", (s1 + s2 + s3) / 3)