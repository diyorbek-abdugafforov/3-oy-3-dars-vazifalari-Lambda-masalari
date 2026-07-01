# F = C * 9/5 + 32 farangetga o'tkazish formulasi
kupaytma = lambda c: c*9/5
def faranget(c):
    faranget=kupaytma(c)+32
    return faranget

gradus = float(input("Harorarni kiriting(selsiyda): "))
print(f"{gradus} C = {faranget(gradus)} F" )
