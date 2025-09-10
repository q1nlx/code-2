## Ülesanne 1
print("Ülesanne 1")
number1 = int(input("Sisesta esimene täisarv: "))
number2 = int(input("Sisesta teine täisarv: "))

summa = number1 + number2
print("Summa: ", summa)

vahe = number1 - number2
print("Vahe: ", vahe)

korrutis = number1 * number2
print("Korrutis: ", korrutis)

print("Ülesanne 2")

name = input("Sisesta sinu nimi: ")
vanus = int(input("Sisesta sinu vanus: "))
vanuscounted = 2025 - vanus

print("Tere, ", name, "!")
print("Sinu sünniaasta on: ", vanuscounted)

# Ülesanne 3



print("Ülesanne 4")

seconds = int(input("Sisesta sekundid: "))
if seconds < 1:
    print("incorrect number")
minutescalc = float(seconds % 3600) // 60
hourscalc = float(seconds // 60)
secondscalc = seconds % 60

if seconds > 0:
    print("Tegemist ajaga (HH:MM:SS): ", hourscalc, ":", minutescalc, ":", secondscalc)





print("Ülesanne 3")

arv1 = float(input("Sisesta esimene arv (a): "))
arv2 = float(input("Sisesta teine arv (b): "))

print("Enne vahetamist: a =", arv1, "b =", arv2)
print("Peale vahetamist: a =", arv2, "b =", arv1)
