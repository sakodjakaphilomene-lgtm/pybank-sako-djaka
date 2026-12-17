# Étape 1 — Fiche client
# 1. Déclare les variables du client
nom = "Doe" # TODO : str
prenom = "John" # TODO : str
solde = 1000.00 # TODO : int ou float ? Justifie en commentaire
#float car le solde peut contenir des centimes mais reste limiter
code_pin = "1234" # TODO : quel type ? Justifie
#str car avec int , on peut avoir des erreurs si le code commence par 0
est_bloque = False # TODO : bool
# 2. Affiche la fiche
print(f"Client : {prenom} {nom}")
# TODO : affiche le solde avec 2 décimales (indice : {valeur:.2f})
print(f"Solde : {solde:.2f}")
# TODO : affiche le type de chaque variable avec type()
print(f"Type de nom : {type(nom)}")
print(f"Type de prenom : {type(prenom)}")
print(f"Type de solde : {type(solde)}")
print(f"Type de code_pin : {type(code_pin)}")
print(f"Type de est_bloque : {type(est_bloque)}")
# 3. Demande un montant et affiche le nouveau solde
while True:
    saisie = input("Montant à ajouter : ").strip().replace(",", ".")

    try:
        montant = float(saisie)
        nouveau_solde = round(solde + montant, 2)
        print(f"Nouveau solde : {nouveau_solde:.2f}")
        break
    except ValueError:
        print("Erreur : veuillez saisir un nombre valide.")