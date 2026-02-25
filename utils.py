"""
Module contenant les fonctions de calcul statistique.
"""

"""
Module utils pour le projet StudentStats.
Contient les fonctions de calcul statistique sur une liste de notes.
"""


def calcul_moyenne(liste_notes):
    """
    Calcule la moyenne d'une liste de notes.

    Args:
        liste_notes (list): liste de nombres (int ou float).

    Returns:
        float: moyenne des notes.
    """
    if len(liste_notes) == 0:
        return 0.0

    somme = sum(liste_notes)
    moyenne = somme / len(liste_notes)

    return moyenne


def trouver_max(liste_notes):
    """
    Retourne la note maximale d'une liste.

    Args:
        liste_notes (list): liste de nombres (int ou float).

    Returns:
        float: valeur maximale de la liste.
    """
    if len(liste_notes) == 0:
        return 0.0

    maximum = max(liste_notes)

    return maximum


def trouver_min(liste_notes):
    """
    Retourne la note minimale d'une liste.

    Args:
        liste_notes (list): liste de nombres (int ou float).

    Returns:
        float: valeur minimale de la liste.
    """
    if len(liste_notes) == 0:
        return 0.0

    minimum = min(liste_notes)

    return minimum
