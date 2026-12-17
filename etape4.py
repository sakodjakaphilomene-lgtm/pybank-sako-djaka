# Étape 4 — Rendu des billets
coupures = [50, 20, 10]

# Étape 4A — Algorithme glouton (stock illimité)
montant = int(input("Montant à retirer : "))
reste = montant
total_distribue = 0
for billet in coupures:
    nombre = reste // billet   # combien de billets de cette valeur
    reste = reste % billet     # ce qu'il reste à distribuer
    total_distribue = total_distribue + nombre * billet
    if nombre > 0:
        print(f"{nombre} x {billet} €")

# Vérification : recalcule le total distribué et compare-le à montant
if total_distribue == montant:
    print("Vérification OK")
else:
    print(f"Erreur : {reste} € ne peuvent pas être rendus")


# Étape 4B — Avec un stock de billets limité
stock = [2, 5, 20]  # 2 billets de 50 €, 5 de 20 €, 20 de 10 €
print(f"\nAvec le stock {stock} :")

reste = montant
billets = []
for i in range(len(coupures)):  # i relie coupures[i] et stock[i]
    nombre = reste // coupures[i]
    if nombre > stock[i]:       # « minimum » sans min()
        nombre = stock[i]
    billets.append(nombre)
    reste = reste - nombre * coupures[i]

if reste != 0:
    # Le stock n'est modifié qu'une fois le retrait jugé possible
    print("Retrait impossible, stock inchangé")
else:
    for i in range(len(coupures)):
        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")
        stock[i] = stock[i] - billets[i]
print(f"Stock : {stock}")
