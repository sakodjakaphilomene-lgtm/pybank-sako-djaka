# PyBank — Simulation d'un distributeur automatique (DAB)

- **Nom** : SAKO
- **Prénom** : Djaka
- **Classe** : BTS SIO 2

## Lancer le programme

Python 3 est requis, sans aucune bibliothèque externe.

```bash
python pybank.py
```

Code PIN : `1234`. Solde de départ : 350 €. Stock du distributeur : 2 billets de 50 €, 5 de 20 € et 20 de 10 €.

## Fichiers

| Fichier | Contenu |
|---|---|
| `etape1.py` | Fiche client : variables, types, saisie et conversion |
| `etape2.py` | Dépôt et retrait avec les règles métier |
| `etape3.py` | Code PIN (3 essais) et menu en boucle avec saisie protégée |
| `etape4.py` | Rendu des billets : algorithme glouton, puis avec stock limité |
| `etape5.py` | Historique et statistiques sans `sum`, `max` ni `min` |
| `etape6.py` | Tout le programme découpé en fonctions |
| `etape7.py` | Recherche séquentielle, tri à bulles, rendu optimal (bonus) |
| `pybank.py` | **Version finale complète** |
| `reflexion.md` | Réponses aux questions « Réfléchis d'abord » |

## Fonctionnalités

1. **Solde** : affichage avec 2 décimales
2. **Dépôt** : montant strictement positif, 2 000 € maximum
3. **Retrait** : montant strictement positif, multiple de 10, 500 € maximum, inférieur ou égal au solde ; billets rendus avec le moins de billets possible selon le stock (retrait refusé et stock inchangé si le distributeur ne peut pas rendre le montant)
4. **Historique** : opérations numérotées (dépôts en positif, retraits en négatif)
5. **Statistiques** : total, plus gros dépôt et plus gros retrait, nombre de retraits, montant moyen retiré, 3 dernières opérations (historique vide géré)
6. **Rechercher** : toutes les positions d'un montant dans l'historique (recherche séquentielle)
7. **Historique trié** : tri à bulles sur une copie, sans modifier l'historique

Autres règles : la carte est bloquée après 3 codes PIN faux, et une saisie non numérique est redemandée au lieu de faire planter le programme.

## Bonus réalisés

- **Tri à bulles optimisé** : arrêt anticipé dès qu'un passage ne fait aucun échange (`tri_bulles`)
- **1 € de frais à partir du 4e retrait** de la session (`operation_retrait` dans `pybank.py`)
- **Rendu optimal avec des billets de 50, 30 et 20 €** : teste toutes les combinaisons avec des boucles imbriquées (`rendu_optimal` dans `etape7.py`)
