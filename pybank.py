# PyBank — version finale complète (étapes 1 à 7 + bonus)
# Lancer : python pybank.py   |   Code PIN : 1234
CODE_PIN = "1234"
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000
FRAIS_RETRAIT = 1  # bonus : 1 € de frais à partir du 4e retrait de la session


def verifier_pin(code_attendu):
    """Renvoie True si le bon code est saisi en 3 essais maximum, sinon False."""
    essais = 0
    while essais < 3:
        if input("Code PIN : ") == code_attendu:
            return True
        essais = essais + 1
        if essais < 3:
            print(f"Code faux : {3 - essais} essai(s) restant(s)")
    return False


def saisir_montant():
    """Redemande tant que la saisie n'est pas un entier positif, puis le renvoie."""
    saisie = input("Montant : ")
    while not saisie.isdigit():
        print("Erreur : saisis un nombre entier positif")
        saisie = input("Montant : ")
    return int(saisie)


def deposer(solde, montant):
    """Renvoie le nouveau solde, inchangé si le dépôt est refusé."""
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant > PLAFOND_DEPOT:
        print("Erreur : plafond de dépôt dépassé")
    else:
        solde = solde + montant
    return solde


def retirer(solde, montant, frais=0):
    """Applique les 4 règles de l'étape 2 (+ frais éventuels).
    Renvoie le nouveau solde, ou le solde inchangé si refus."""
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant % 10 != 0:
        print("Erreur : pas un multiple de 10")
    elif montant > PLAFOND_RETRAIT:
        print("Erreur : plafond de retrait dépassé")
    elif montant + frais > solde:
        print("Erreur : solde insuffisant")
    else:
        solde = solde - montant - frais
    return solde


def rendre_billets(montant, coupures, stock):
    """Renvoie le nombre de billets par coupure, ou [] si impossible.
    Ne modifie pas le stock."""
    reste = montant
    billets = []
    for i in range(len(coupures)):
        nombre = reste // coupures[i]
        if nombre > stock[i]:
            nombre = stock[i]
        billets.append(nombre)
        reste = reste - nombre * coupures[i]
    if reste != 0:
        return []
    return billets


def somme(liste):
    total = 0
    for valeur in liste:
        total = total + valeur
    return total


def maximum(liste):
    """liste non vide : on part du premier élément, jamais de 0."""
    plus_grand = liste[0]
    for valeur in liste:
        if valeur > plus_grand:
            plus_grand = valeur
    return plus_grand


def minimum(liste):
    plus_petit = liste[0]
    for valeur in liste:
        if valeur < plus_petit:
            plus_petit = valeur
    return plus_petit


def afficher_menu():
    print("\n1. Solde  2. Dépôt  3. Retrait  4. Historique  5. Statistiques"
          "\n6. Rechercher  7. Historique trié  0. Quitter")


def afficher_historique(historique):
    if len(historique) == 0:
        print("Aucune opération")
    for i in range(len(historique)):
        print(f"{i + 1}. {historique[i]:+} €")


def afficher_statistiques(historique):
    if len(historique) == 0:
        print("Aucune opération")
        return
    depots = []
    retraits = []
    for op in historique:
        if op > 0:
            depots.append(op)
        else:
            retraits.append(op)
    print(f"Total : {somme(historique):+} €")
    if len(depots) > 0:
        print(f"Plus gros dépôt : {maximum(depots)} €")
    else:
        print("Plus gros dépôt : aucun")
    if len(retraits) > 0:
        print(f"Plus gros retrait : {-minimum(retraits)} €")
        print(f"Nombre de retraits : {len(retraits)}")
        print(f"Montant moyen retiré : {-somme(retraits) / len(retraits):.2f} €")
    else:
        print("Plus gros retrait : aucun")
        print("Nombre de retraits : 0")
    print("3 dernières opérations :")
    for op in historique[-3:]:
        print(f"  {op:+} €")


def operation_depot(solde, historique):
    montant = saisir_montant()
    nouveau = deposer(solde, montant)
    if nouveau != solde:
        historique.append(montant)
        print(f"Dépôt accepté. Solde : {nouveau:.2f} €")
    return nouveau


def operation_retrait(solde, historique, coupures, stock):
    nb_retraits = 0
    for op in historique:
        if op < 0:
            nb_retraits = nb_retraits + 1
    frais = 0
    if nb_retraits >= 3:  # 4e retrait ou plus
        frais = FRAIS_RETRAIT
        print(f"Frais de {FRAIS_RETRAIT} € appliqués à partir du 4e retrait")
    montant = saisir_montant()
    nouveau = retirer(solde, montant, frais)
    if nouveau == solde:
        return solde
    billets = rendre_billets(montant, coupures, stock)
    if billets == []:
        print("Retrait impossible : billets insuffisants dans le distributeur")
        return solde
    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]
        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")
    historique.append(-(montant + frais))
    print(f"Retrait accepté. Solde : {nouveau:.2f} €")
    return nouveau

# Partie A — Recherche séquentielle
def rechercher(liste, valeur):
    """Renvoie la liste de toutes les positions (à partir de 1) où valeur apparaît.
    On parcourt toute la liste pour trouver toutes les occurrences."""
    positions = []
    for i in range(len(liste)):
        if liste[i] == valeur:
            positions.append(i + 1)
    return positions


def rechercher_premiere(liste, valeur):
    """Variante avec drapeau : s'arrête dès la première occurrence.
    Renvoie la position (à partir de 1) ou 0 si absente."""
    i = 0
    trouve = False
    while i < len(liste) and not trouve:
        if liste[i] == valeur:
            trouve = True
        else:
            i = i + 1
    if trouve:
        return i + 1
    return 0


# Partie B — Tri à bulles (optimisé avec arrêt anticipé : bonus)
def tri_bulles(liste):
    tab = liste.copy()  # on ne touche pas à la liste d'origine
    n = len(tab)
    for i in range(n - 1):
        echange = False
        for j in range(n - 1 - i):  # les i derniers sont déjà à leur place
            if tab[j] > tab[j + 1]:
                tab[j], tab[j + 1] = tab[j + 1], tab[j]
                echange = True
        if not echange:  # aucun échange : la liste est triée, on s'arrête
            break
    return tab


# Bonus — Rendu optimal avec des billets de 50, 30 et 20 € (toutes les combinaisons)
def rendu_optimal(montant):
    """Teste toutes les combinaisons avec des boucles imbriquées.
    Renvoie [nb50, nb30, nb20] avec le moins de billets, ou [] si impossible."""
    meilleur = []
    for a in range(montant // 50 + 1):
        for b in range((montant - 50 * a) // 30 + 1):
            reste = montant - 50 * a - 30 * b
            if reste % 20 == 0:
                c = reste // 20
                if meilleur == [] or a + b + c < meilleur[0] + meilleur[1] + meilleur[2]:
                    meilleur = [a, b, c]
    return meilleur


def operation_recherche(historique):
    print("Montant recherché (négatif pour un retrait) :")
    saisie = input("Montant : ")
    while not saisie.lstrip("-").isdigit():
        print("Erreur : saisis un nombre entier")
        saisie = input("Montant : ")
    positions = rechercher(historique, int(saisie))
    if len(positions) == 0:
        print("Aucune opération de ce montant")
    else:
        print(f"Trouvé en position(s) : {positions}")


def afficher_historique_trie(historique):
    trie = tri_bulles(historique)
    if len(trie) == 0:
        print("Aucune opération")
    for op in trie:
        print(f"  {op:+} €")


def main():
    solde = 350
    historique = []
    coupures = [50, 20, 10]
    stock = [2, 5, 20]
    if not verifier_pin(CODE_PIN):
        print("Carte bloquée")
        return
    print("Bienvenue")
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Choix : ")
        if choix == "1":
            print(f"Solde : {solde:.2f} €")
        elif choix == "2":
            solde = operation_depot(solde, historique)
        elif choix == "3":
            solde = operation_retrait(solde, historique, coupures, stock)
        elif choix == "4":
            afficher_historique(historique)
        elif choix == "5":
            afficher_statistiques(historique)
        elif choix == "6":
            operation_recherche(historique)
        elif choix == "7":
            afficher_historique_trie(historique)
        elif choix != "0":
            print("Choix invalide")
    print("Au revoir")


if __name__ == "__main__":
    main()
