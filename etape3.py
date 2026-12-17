# Étape 3 — Code PIN et menu
CODE_PIN = "1234"
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000
solde = 350

# Étape 3A — Code PIN
essais = 0
code_ok = False
while essais < 3 and not code_ok:  # condition de sortie double
    saisie = input("Code PIN : ")
    if saisie == CODE_PIN:
        code_ok = True
    else:
        essais = essais + 1
        if essais < 3:
            print(f"Code faux : {3 - essais} essai(s) restant(s)")

if code_ok:
    print("Bienvenue")
else:
    print("Carte bloquée")

# Étape 3B — Menu : il ne s'affiche que si le code est bon
if code_ok:
    choix = ""
    while choix != "0":
        print("1. Solde  2. Dépôt  3. Retrait  0. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2" or choix == "3":
            # Saisie répétée tant que ce n'est pas un nombre (while + isdigit)
            saisie = input("Montant : ")
            while not saisie.isdigit():
                print("Erreur : saisis un nombre entier positif")
                saisie = input("Montant : ")
            montant = int(saisie)

            if choix == "2":  # règles de dépôt de l'étape 2
                if montant <= 0:
                    print("Erreur : montant invalide")
                elif montant > PLAFOND_DEPOT:
                    print("Erreur : plafond de dépôt dépassé")
                else:
                    solde = solde + montant
                    print(f"Dépôt accepté. Solde : {solde:.2f} €")
            else:  # règles de retrait de l'étape 2
                if montant <= 0:
                    print("Erreur : montant invalide")
                elif montant % 10 != 0:
                    print("Erreur : pas un multiple de 10")
                elif montant > PLAFOND_RETRAIT:
                    print("Erreur : plafond de retrait dépassé")
                elif montant > solde:
                    print("Erreur : solde insuffisant")
                else:
                    solde = solde - montant
                    print(f"Retrait accepté. Solde : {solde:.2f} €")

        elif choix != "0":
            # Message si le choix n'existe pas
            print("Choix invalide")

    print("Au revoir")
