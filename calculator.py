a = 10
b = 5
c = a + b
print(f"Calculator: {a} + {b} este {c}")
def scadere ():
    d = a - b
    return d
rezultat = scadere()
print(f"Mesaj de pe branchul MAIN:", rezultat)
print(f"Mesaj de pe branchul SCADERE", rezultat)
