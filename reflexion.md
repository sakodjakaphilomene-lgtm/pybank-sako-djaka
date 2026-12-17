# Réflexion — réponses aux questions « Réfléchis d'abord »

## Étape 1 — Fiche client

1. **Informations d'un client** : nom (`str`), prénom (`str`), numéro de compte (`str`, car il peut commencer par 0 et on ne calcule pas avec), solde (`float`), code PIN (`str`), carte bloquée (`bool`), nombre d'essais PIN (`int`).
2. **Solde : int ou float ?** `0.1 + 0.2` donne `0.30000000000000004`. Les `float` ne représentent pas exactement les décimales, ce qui crée de petites erreurs d'arrondi. J'utilise quand même un `float` pour pouvoir stocker les centimes, mais j'arrondis à l'affichage (`:.2f`) et avec `round()`. Une banque réelle stockerait plutôt des centimes en `int` (ou utiliserait `Decimal`).
3. **PIN "0420"** : c'est un `str`. Avec `int("0420")` on obtient `420` : le zéro de tête disparaît et le code n'a plus 4 chiffres. On ne fait aucun calcul avec un PIN, donc `str` est le bon type.
4. **input()** renvoie toujours un `str`. `"100" + 50` provoque une `TypeError` (on ne peut pas ajouter un texte et un nombre). `"100" * 3` donne `"100100100"` (le texte est répété).

**Test 12.5** : avec `int()`, la saisie `12.5` plante (`ValueError`), car `int()` n'accepte que des entiers écrits sans virgule. Avec `float()` elle fonctionne. J'ai choisi `float()` et j'accepte aussi la virgule (`12,5`).

**Point de contrôle** : `type(input())` vaut toujours `str`, car le clavier envoie du texte : c'est au programme de le convertir.

## Étape 2 — Dépôt et retrait

1. **Pseudo-code du retrait** :
   ```
   SI montant <= 0 ALORS erreur « montant invalide »
   SINON SI montant % 10 != 0 ALORS erreur « pas un multiple de 10 »
   SINON SI montant > 500 ALORS erreur « plafond dépassé »
   SINON SI montant > solde ALORS erreur « solde insuffisant »
   SINON solde ← solde - montant
   ```
   Il y a **4 cas d'erreur**. On teste d'abord la validité du montant, puis les règles du distributeur, et enfin le solde. Exemple où l'ordre change le message : un retrait de 405 € avec 350 € de solde affiche « pas un multiple de 10 » dans mon ordre, mais « solde insuffisant » si on teste le solde d'abord. De même, 600 € avec 350 € de solde donne « plafond dépassé » dans mon ordre, mais « solde insuffisant » dans l'autre.
2. **Multiple de 10** : `montant % 10 == 0` (le reste de la division par 10 est nul).
3. `=` **affecte** une valeur, `==` **compare** deux valeurs. `and` est vrai si les deux conditions sont vraies, `or` si au moins une l'est.
   Retrait valide en une ligne : `montant > 0 and montant % 10 == 0 and montant <= PLAFOND_RETRAIT and montant <= solde`
4. `not (montant > 0 and montant <= 500)` s'écrit `montant <= 0 or montant > 500` (lois de De Morgan).

## Étape 3 — Code PIN et menu

1. Un **compteur** `essais` (int, 0 au départ) et un **drapeau** `code_ok` (bool, False au départ).
2. La boucle s'arrête quand le code est bon **ou** quand les 3 essais sont utilisés : `while essais < 3 and not code_ok:`
3. Trace pour faux, faux, bon :

   | Tour | saisie | essais (après) | code_ok |
   |---|---|---|---|
   | 1 | faux | 1 | False |
   | 2 | faux | 2 | False |
   | 3 | bon (1234) | 2 | True |

   La condition `not code_ok` devient fausse : on sort et on affiche « Bienvenue ».
4. Ici la **condition du while** est plus lisible : on voit dès la première ligne les deux façons de sortir. Avec `break`, il faut lire tout le corps de la boucle pour les comprendre.
5. On utilise une boucle **while**, car on ne sait pas combien de fois l'utilisateur va choisir une opération.
6. Pour ne pas planter avec « abc » :
   ```
   saisie ← input
   TANT QUE saisie n'est pas composée uniquement de chiffres (isdigit) :
       afficher erreur
       saisie ← input
   montant ← int(saisie)
   ```
7. Le code du PIN se place **avant** le menu, et le menu ne s'exécute que si `code_ok` est vrai (`if code_ok:`). Si la carte est bloquée, le menu ne s'affiche jamais.

**Piège isdigit()** : `isdigit()` refuse `-20` et `12.5`. Ce n'est pas un problème ici : un dépôt ou un retrait doit être un entier positif (multiple de 10 pour un retrait).

## Étape 4 — Rendu des billets

1. **180 € à la main** : je prends le plus possible de billets de 50 € : 3 billets (150 €), il reste 30 €. Puis le plus possible de billets de 20 € : 1 billet, il reste 10 €. Puis 1 billet de 10 €, il reste 0. Résultat : 3 × 50, 1 × 20, 1 × 10.
2. `180 // 50 = 3` : le **nombre de billets** de 50 €. `180 % 50 = 30` : ce qu'il **reste** à distribuer.
3. On traite les billets du plus grand au plus petit pour utiliser le moins de billets possible. Dans l'autre sens, on rendrait 18 billets de 10 € pour 180 €.
4. Pseudo-code :
   ```
   reste ← montant
   POUR chaque billet dans [50, 20, 10] :
       nombre ← reste // billet
       reste ← reste % billet
       SI nombre > 0 ALORS afficher nombre x billet
   ```
   Trace pour 270 € :

   | billet | nombre | reste |
   |---|---|---|
   | 50 | 5 | 20 |
   | 20 | 1 | 0 |
   | 10 | 0 | 0 |

5. **Billets 50, 30, 20 et 60 €** : la méthode gloutonne prend 1 × 50, il reste 10 € : aucun billet ne convient, donc **échec**. Pourtant 2 × 30 = 60 € fonctionne (2 billets), tout comme 3 × 20. Conclusion : l'algorithme glouton est rapide mais **ne trouve pas toujours la solution optimale** (ni même une solution) : il ne fonctionne que pour certains systèmes de billets, comme 50/20/10. Le bonus `rendu_optimal()` dans `etape7.py` teste toutes les combinaisons.
6. Il faut relier `coupures[i]` à `stock[i]` avec le **même indice** `i`. `for billet in coupures` donne la valeur mais pas sa position, donc on ne peut pas trouver le stock correspondant : on utilise `for i in range(len(coupures))`.
7. On ne donne que ce qu'il reste :
   ```python
   nombre = reste // coupures[i]
   if nombre > stock[i]:
       nombre = stock[i]
   ```
8. Le retrait est impossible si `reste != 0` à la fin de la boucle. Dans ce cas on **ne touche pas au stock** : on calcule d'abord les billets, et on ne décrémente le stock que si le retrait est possible.

## Étape 5 — Historique et statistiques

1. Avec les retraits en négatif, la **variation totale du solde** est simplement la somme de toute la liste, et le signe indique le type d'opération.
2. Il faut un **accumulateur** `total` initialisé à **0** avant la boucle, puis `total = total + op` à chaque tour.
3. Pour le maximum, on initialise avec le **premier élément de la liste** (`liste[0]`). 0 est un mauvais choix : si tous les nombres sont négatifs (`[-5, -2, -9]`), le maximum trouvé serait 0, qui n'est même pas dans la liste. Le premier élément est toujours correct, car il fait partie de la liste.
4. On compte les retraits avec un compteur qui augmente seulement `if op < 0`. Moyenne = total retiré / nombre de retraits, **seulement si** le nombre de retraits est > 0.
5. Si l'historique est vide, on affiche « Aucune opération ». Planteraient : `liste[0]` (IndexError) dans le maximum, et la division par le nombre de retraits (ZeroDivisionError).
6. Les 3 dernières opérations : la tranche `historique[-3:]` (elle fonctionne même s'il y a moins de 3 éléments).

## Étape 6 — Découper en fonctions

1. Blocs repérés : vérification du PIN → `verifier_pin(code_attendu)` → bool ; saisie protégée → `saisir_montant()` → int ; dépôt → `deposer(solde, montant)` → nouveau solde ; retrait → `retirer(solde, montant)` → nouveau solde ; rendu des billets → `rendre_billets(montant, coupures, stock)` → liste ; statistiques → `somme`, `maximum`, `minimum` ; affichages → `afficher_menu`, `afficher_historique`, `afficher_statistiques`.
2. Une fonction qui calcule doit **renvoyer** (return) son résultat, pas l'afficher : on peut ainsi réutiliser le résultat. Exemple : si `somme()` faisait un `print`, `afficher_statistiques()` (qui appelle `somme()`) afficherait le total une fois de trop, et la fonction renverrait `None`, ce qui empêche de calculer la moyenne.
3. Une variable créée dans une fonction est **locale** : sa **portée** est limitée à la fonction. Si on l'affiche en dehors, on obtient `NameError: name '...' is not defined`.
4. `retirer()` renvoie le nouveau solde, car modifier directement une variable du programme principal n'est pas possible sans `global` (la variable serait locale). Renvoyer le solde rend la fonction indépendante, testable seule (`retirer(100, 50)` → 50), et c'est le programme principal qui décide quoi faire du résultat : `solde = retirer(solde, montant)`.

## Étape 7 — Recherche, tri et démo

1. Recherche séquentielle sur n éléments : **n comparaisons au pire** (absent ou en dernière position), **1 au mieux** (premier élément).
2. Si on veut seulement savoir si l'élément existe, on peut s'arrêter dès qu'on l'a trouvé. `break` est court, mais le drapeau `trouve` dans `while i < len(liste) and not trouve` rend la condition de sortie visible en haut de la boucle (voir `rechercher_premiere()`).
3. Pour afficher **toutes** les positions, on ne s'arrête pas : on parcourt toute la liste et on ajoute chaque indice trouvé dans une liste `positions` (voir `rechercher()`).
4. Exemple avec les cartes 5, 1, 4, 2 :
   - passage 1 : échange 5↔1 → 1 5 4 2 ; échange 5↔4 → 1 4 5 2 ; échange 5↔2 → 1 4 2 5
   - passage 2 : 1 et 4 ne bougent pas ; échange 4↔2 → 1 2 4 5
   - passage 3 : aucun échange.
5. Échange en une ligne : `a, b = b, a` (sans variable temporaire).
6. Après un passage complet, le **plus grand élément est à la fin**. Il faut au maximum **n − 1 passages**.
7. Comme le plus grand élément est déjà en place après chaque passage, le passage suivant peut s'arrêter une case plus tôt : `for j in range(n - 1 - i)`.
8. On trie une **copie** (`liste.copy()`) pour garder l'historique dans l'ordre chronologique : sinon la numérotation des opérations et la recherche par position seraient faussées.

**Bonus — arrêt anticipé** : sur une liste déjà triée, le premier passage ne fait aucun échange, donc on s'arrête après **1 passage au lieu de n − 1** (on économise n − 2 passages).

## Rendu sur Git

1. Un commit par étape montre au formateur **la progression du travail** : on voit ce qui a été fait à chaque étape et dans quel ordre, et on peut revenir à une version précédente en cas d'erreur.
2. Un bon message de commit dit **ce qui a changé** : « Étape 4 : rendu des billets avec stock » est clair, alors que « modif » ne veut rien dire.
3. `__pycache__/` contient des fichiers compilés générés automatiquement par Python sur chaque machine : ils sont inutiles dans le dépôt et se recréent tout seuls.
