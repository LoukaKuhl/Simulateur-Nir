# Démonstrateur scolaire du modulo 97

Ce petit programme Python illustre uniquement le calcul pédagogique de la clé modulo 97 à partir d'une base numérique de 13 chiffres. Il ne constitue pas un outil de création, de vérification administrative ou d'attribution d'un numéro.

## Avertissement de sécurité

**Ne saisissez jamais de données réelles, même pour un essai.** Utilisez uniquement les valeurs inventées pour cet exercice. Le programme ne mémorise pas les champs saisis, ne les journalise pas et ne les affiche pas en clair. Il ne génère aucun ordre d'enregistrement ni aucun identifiant non attribué. La clé et la base sont masquées à l'écran.

Le périmètre de validation est volontairement limité à des champs de démonstration : genre `1` ou `2`, année sur deux chiffres, mois de `01` à `12`, département de `01` à `95`, commune de `001` à `999` et ordre de `001` à `999`. Les cas particuliers administratifs ne sont pas pris en charge. Le calcul de clé seul ne confirme ni l'existence, ni l'attribution, ni la validité d'un numéro.

## Utilisation

Python 3 suffit. Depuis ce dossier, lancez le menu :

```sh
python3 menu_securite_sociale.py
```

Choisissez l'option 1 et entrez exclusivement les champs synthétiques indiqués ci-dessous. Exemple fictif, présenté masqué : genre `*`, année `**`, mois `**`, département `**`, commune `***`, ordre `***`. Le programme n'affiche que des astérisques pour les valeurs calculées.

L'option 2 rappelle la formule, sans produire de valeur. Le menu n'effectue aucune recherche exhaustive de combinaisons.

## Tests

Les tests utilisent uniquement la bibliothèque standard `unittest` et des valeurs synthétiques :

```sh
python3 -m unittest -v
```

## Fichiers

- `menu_securite_sociale.py` contient les fonctions de validation et de calcul ainsi que le menu interactif.
- `test_menu_securite_sociale.py` vérifie le calcul, le masquage et les entrées refusées.
