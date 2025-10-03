"""Programme principal pour la lecture de données dans un fichier CSV"""
#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    with open(filename, mode='r', encoding='utf8') as f:
        l = []
        for line in f:
            # Remplace les virgules par des points-virgules si besoin, puis découpe
            sous_liste = [int(x) for x in line.strip().replace(',', ';').split(';')]
            l.append(sous_liste)
    return l

def get_list_k(data, k):
    """retourne le contenu du fichier <filename> à la ligne k

    Args:
        data (list): liste de listes
        k : indice de la liste à retourner

    Returns:
        list: le contenu du fichier à la ligne k
    """
    return data[k]

def get_first(l):
    """retourne le premier élément de la liste l

    Args:
        l (list): liste dont on veut le premier élément

    Returns:
        l[0]: le premier élément de la liste
    """
    return l[0]

def get_last(l):
    """retourne le dernier élément de la liste l

    Args:
        l (list): liste dont on veut le dernier élément

    Returns:
        l[-1]: le dernier élément de la liste
    """
    return l[-1]

def get_max(l):
    """retourne l'élément le plus grand de la liste l

    Args:
        l (list): liste dont on veut le plus grand élément

    Returns:
        max(l): l'élément le plus grand de la liste
    """
    return max(l)

def get_min(l):
    """retourne l'élément le plus petit de la liste l

    Args:
        l (list): liste dont on veut le plus petit élément

    Returns:
        min(l): l'élément le plus petit de la liste
    """
    return min(l)

def get_sum(l):
    """retourne la somme de la liste l

    Args:
        l (list): liste dont on veut la somme

    Returns:
        sum(l): la somme des éléments de la liste
    """
    return sum(l)


#### Fonction principale


def main():
    """fonction principale"""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
