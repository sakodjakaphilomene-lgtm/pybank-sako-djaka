# Étape 2 — Dépôt et retrait
solde = 350
PLAFOND_RETRAIT = 500  # en majuscules : convention pour une constante
PLAFOND_DEPOT = 2000

operation = input("Dépôt (D) ou retrait (R) ? ").upper()
montant = int(input("Montant : "))  # "abc" plante encore : corrigé à l'étape 3

if operation == "D":
    # Vérifier montant > 0 et montant <= PLAFOND_DEPOT
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant > PLAFOND_DEPOT:
        print(f"Erreur : plafond de dépôt dépassé ({PLAFOND_DEPOT} € max)")
    else:
        solde = solde + montant
        print("Dépôt accepté")
elif operation == "R":
    # 4 vérifications, une branche par erreur, message précis
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant % 10 != 0:
        print("Erreur : pas un multiple de 10")
    elif montant > PLAFOND_RETRAIT:
        print(f"Erreur : plafond de retrait dépassé ({PLAFOND_RETRAIT} € max)")
    elif montant > solde:
        print("Erreur : solde insuffisant")
    else:
        solde = solde - montant
        print("Retrait accepté")
else:
    print("Opération inconnue")

print(f"Solde : {solde:.2f} €")
