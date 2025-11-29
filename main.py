# 1-mashq
uzunlik = lambda s: len(s)

print(uzunlik("Salom"))


# 2-mashq
tekshir = lambda n: "musbat" if n > 0 else ("manfiy" if n < 0 else "nol")


print(tekshir(10))
print(tekshir(-3))
print(tekshir(0))


# 3-mashq
yuzasi = lambda asos, balandlik: 0.5 * asos * balandlik

print(yuzasi(10, 6))


# 4-mashq
def juftmi(son):
    return son % 2 == 0

print(juftmi(8))
print(juftmi(7))

# 5-mashq
katta10 = lambda n: n > 10

print(katta10(15))
print(katta10(7))
