# Étape 7 — Recherche séquentielle et tri à bulles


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


if __name__ == "__main__":
    historique = [200, -50, -100, 300, -20, -50]
    print("Historique :", historique)

    saisie = input("Montant à rechercher : ")
    while not saisie.lstrip("-").isdigit():
        print("Erreur : saisis un nombre entier")
        saisie = input("Montant à rechercher : ")
    positions = rechercher(historique, int(saisie))
    if len(positions) == 0:
        print("Aucune opération de ce montant")
    else:
        print(f"Trouvé en position(s) : {positions}")

    print("Historique trié :", tri_bulles(historique))
    print("Historique d'origine :", historique)
    print("tri_bulles([5, 1, 4, 2]) =", tri_bulles([5, 1, 4, 2]))  # attendu : [1, 2, 4, 5]
    print("Rendu optimal de 60 € en 50/30/20 :", rendu_optimal(60))  # [0, 2, 0]
