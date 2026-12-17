# Étape 5 — Historique et statistiques
# Un dépôt est stocké en positif, un retrait en négatif.
historique = [200, -50, -100, 300, -20]

if len(historique) == 0:
    print("Aucune opération")
else:
    # 1. Affichage numéroté
    for i in range(len(historique)):
        print(f"{i + 1}. {historique[i]:+} €")  # :+ affiche toujours le signe

    # 2. Somme = variation totale du solde (accumulateur)
    total = 0
    for op in historique:
        total = total + op
    print(f"Total : {total:+} €")

    # 3. Plus gros dépôt et plus gros retrait (sans max ni min)
    #    On n'initialise pas à 0 : on part du premier élément trouvé (None = rien trouvé)
    plus_gros_depot = None
    plus_gros_retrait = None
    for op in historique:
        if op > 0 and (plus_gros_depot is None or op > plus_gros_depot):
            plus_gros_depot = op
        if op < 0 and (plus_gros_retrait is None or op < plus_gros_retrait):
            plus_gros_retrait = op
    if plus_gros_depot is None:
        print("Plus gros dépôt : aucun")
    else:
        print(f"Plus gros dépôt : {plus_gros_depot} €")
    if plus_gros_retrait is None:
        print("Plus gros retrait : aucun")
    else:
        print(f"Plus gros retrait : {-plus_gros_retrait} €")

    # 4. Nombre de retraits et montant moyen retiré (attention à la division par zéro)
    nombre_retraits = 0
    total_retire = 0
    for op in historique:
        if op < 0:
            nombre_retraits = nombre_retraits + 1
            total_retire = total_retire - op
    print(f"Nombre de retraits : {nombre_retraits}")
    if nombre_retraits > 0:
        print(f"Montant moyen retiré : {total_retire / nombre_retraits:.2f} €")
    else:
        print("Montant moyen retiré : aucun retrait")

    # 5. Les 3 dernières opérations (tranche avec index négatif)
    print("3 dernières opérations :")
    for op in historique[-3:]:
        print(f"  {op:+} €")
