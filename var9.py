stroka = input("введите строку: ")
stroka = stroka.lower()
sim = {}
for i in stroka:
    if i == " ":
        continue
    if i not in sim:
        sim[i] = 1
    else:
        sim[i] += 1
pari = []
for b, n in sim.items():
    pari.append((n, b))
pari.sort(reverse=True)
#print(sim)
#print(pari)
#print(pari[:3])
max_pari = pari[:3]
for n, b in max_pari:
  print(b, "=", n)
