# Calcul de remise

Lab 3 du cours *Introduction à Python* : opérations, comparaisons et logique, avec une petite caisse de magasin comme projet.

## Les règles

| Condition | Remise |
|---|---|
| Le client est étudiant | 10 % |
| Le client est fidèle depuis 5 ans ou plus | 15 % |
| Code `PROMO10` | 10 % |
| Code `RENTREE` | 5 % |
| Le prix dépasse 100 € | 5 € |

Les remises s'additionnent et se calculent sur le prix de départ. Le prix final ne descend jamais sous 0 €.

## La caisse

`python mini_reduction.py` traite les clients l'un après l'autre. Appuyer sur Entrée sans prix ferme la caisse.

```text
Prix du produit (€) : 150
Fidélité (en années) : 5
Êtes-vous étudiant ? (o/n) o
Code promo (ou Entrée) :
Réduction totale : 42.50 €
Prix final : 107.50 €

Prix du produit (€) :
Caisse fermée : 1 client(s), 107.50 € encaissés.
```

Pour 150 € : 15 € (étudiant) + 22,50 € (fidélité) + 5 € (plus de 100 €) = 42,50 €.

## La vérification

`python scenarios.py` compare 10 cas dont le prix final est connu d'avance avec le résultat du programme.

```text
  Prix  Étudiant  Fidélité  Code       Obtenu  Attendu
    80  oui       0 ans     -           72.00    72.00  OK
    80  non       5 ans     -           68.00    68.00  OK
   150  oui       5 ans     -          107.50   107.50  OK
```

## Les exercices

`python lab3_operations.py` reprend les trois premières parties du lab : la durée d'une soirée films avec `//` et `%`, les comparaisons, le piège de `0.1 + 0.2` et une table de vérité.
