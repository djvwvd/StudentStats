"""
Point d'entrée principal du module StudentStats.
"""
"""
Fichier principal du projet StudentStats.
"""

from utils import calcul_moyenne, trouver_max, trouver_min


def main():
    """
    Fonction principale pour tester les statistiques.
    """
    notez = [12, 15, 9, 18, 14]

    print("Moyenne :", calcul_moyenne(notez))
    print("Maximum :", trouver_max(notez))
    print("Minimum :", trouver_min(notez))


if __name__ == "__main__":
    main()
