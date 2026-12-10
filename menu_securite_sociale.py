"""Démonstrateur scolaire du calcul de clé modulo 97 sur données fictives uniquement."""

from __future__ import annotations


def valider_composants(genre: str, annee: str, mois: str, departement: str,
                       commune: str, ordre: str) -> str:
    """Valide les champs synthétiques et renvoie la base de 13 chiffres."""
    champs = {
        "genre": (genre, 1, ("1", "2")),
        "année": (annee, 2, None),
        "mois": (mois, 2, None),
        "département": (departement, 2, None),
        "commune": (commune, 3, None),
        "ordre": (ordre, 3, None),
    }
    for nom, (valeur, longueur, choix) in champs.items():
        if not isinstance(valeur, str) or len(valeur) != longueur or not valeur.isascii() or not valeur.isdigit():
            raise ValueError(f"Le champ {nom} doit contenir exactement {longueur} chiffres ASCII.")
        if choix is not None and valeur not in choix:
            raise ValueError("Le genre doit être 1 ou 2.")
    if not 1 <= int(mois) <= 12:
        raise ValueError("Le mois doit être compris entre 01 et 12.")
    if not 1 <= int(departement) <= 95:
        raise ValueError("Le département doit être compris entre 01 et 95 dans cette démonstration.")
    if int(commune) == 0:
        raise ValueError("Le code commune synthétique doit être compris entre 001 et 999.")
    if int(ordre) == 0:
        raise ValueError("L'ordre doit être compris entre 001 et 999; aucune valeur n'est générée automatiquement.")
    return genre + annee + mois + departement + commune + ordre


def calculer_cle(base: str) -> str:
    """Calcule la clé pédagogique : 97 moins le reste de la base modulo 97."""
    if not isinstance(base, str) or len(base) != 13 or not base.isascii() or not base.isdigit():
        raise ValueError("La base doit contenir exactement 13 chiffres ASCII.")
    return f"{97 - (int(base) % 97):02d}"


def masquer_valeur(valeur: str) -> str:
    """Masque tous les chiffres d'une chaîne numérique sans la conserver."""
    if not isinstance(valeur, str) or not valeur.isascii() or not valeur.isdigit():
        raise ValueError("La valeur à masquer doit être numérique.")
    return "*" * len(valeur)


def demander(prompt: str, longueur: int, *, minimum: int | None = None,
             maximum: int | None = None) -> str:
    """Demande une valeur sans la réafficher ni l'inclure dans les erreurs."""
    while True:
        valeur = input(prompt).strip()
        valide = (len(valeur) == longueur and valeur.isascii() and valeur.isdigit())
        if valide and minimum is not None:
            valide = minimum <= int(valeur) <= maximum
        if valide:
            return valeur
        print("Entrée invalide. Vérifiez le format demandé; la valeur saisie n'est pas affichée.")


def demonstration_saisie() -> None:
    """Calcule une clé à partir de champs que l'utilisateur déclare fictifs."""
    print("Démonstration scolaire : saisissez uniquement des valeurs inventées.")
    genre = input("Genre de démonstration (1 ou 2) : ").strip()
    annee = demander("Année sur deux chiffres : ", 2)
    mois = demander("Mois (01 à 12) : ", 2, minimum=1, maximum=12)
    departement = demander("Département (01 à 95) : ", 2, minimum=1, maximum=95)
    commune = demander("Code commune fictif (001 à 999) : ", 3, minimum=1, maximum=999)
    ordre = demander("Ordre fictif (001 à 999) : ", 3, minimum=1, maximum=999)
    try:
        base = valider_composants(genre, annee, mois, departement, commune, ordre)
    except ValueError as erreur:
        print(f"Entrées refusées : {erreur}")
        return
    cle = calculer_cle(base)
    print(f"Base masquée : {masquer_valeur(base)}")
    print(f"Clé calculée : {masquer_valeur(cle)}")
    print("Aucun identifiant complet n'est affiché ni enregistré.")


def expliquer_formule() -> None:
    """Présente l'opération sans construire ni rechercher des identifiants."""
    print("La clé pédagogique est 97 - (base modulo 97), sur une base de 13 chiffres.")
    print("Ce calcul isolé ne vérifie ni l'attribution ni la validité administrative d'un numéro.")


def menu() -> None:
    while True:
        print("\nDémonstrateur modulo 97 — données synthétiques uniquement")
        print("1 - Calculer à partir de champs fictifs")
        print("2 - Afficher la formule")
        print("0 - Quitter")
        choix = input("Choix : ").strip()
        if choix == "1":
            demonstration_saisie()
        elif choix == "2":
            expliquer_formule()
        elif choix == "0":
            print("Au revoir.")
            return
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
