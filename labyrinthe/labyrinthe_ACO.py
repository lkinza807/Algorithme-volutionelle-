
import random
from collections import defaultdict

LABYRINTHE = [
    [0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0]
]

N, M = len(LABYRINTHE), len(LABYRINTHE[0])
DEPART = (0, 0)
SORTIE = (9, 9)

MOUVEMENTS = ['H', 'B', 'G', 'D']

DIRECTIONS = {
    'H': (-1, 0),
    'B': (1, 0),
    'G': (0, -1),
    'D': (0, 1)
}

def voisins(position):
    x, y = position
    result = []

    for mouvement, (dx, dy) in DIRECTIONS.items():
        nx, ny = x + dx, y + dy

        if (0 <= nx < N and 0 <= ny < M and LABYRINTHE[nx][ny] == 0):
            result.append(((nx, ny), mouvement))

    return result


def distance(p):
    return abs(p[0] - SORTIE[0]) + abs(p[1] - SORTIE[1])


def construire_chemin(pheromones, alpha=1, beta=3):
    position = DEPART
    chemin = [position]
    mouvements = []
    visites = {position}

    for _ in range(N * M):
        if position == SORTIE:
            break

        candidats = [
            (suivant, mouvement)
            for suivant, mouvement in voisins(position)
            if suivant not in visites
        ]

        if not candidats:
            break

        poids = []

        for suivant, mouvement in candidats:
            tau = pheromones[(position, suivant)]
            eta = 1 / (distance(suivant) + 1)

            poids.append((tau ** alpha) * (eta ** beta))

        total = sum(poids)
        choix = random.choices(candidats,weights=poids,k=1)[0]

        suivant, mouvement = choix
        position = suivant

        chemin.append(position)
        mouvements.append(mouvement)
        visites.add(position)

    return chemin, mouvements


def evaluer(chemin):
    position = chemin[-1]
    dist = distance(position)

    return dist + len(chemin) * 0.1


def ACO(iterations=200, nombre_fourmis=30,
        evaporation=0.3, Q=10):

    pheromones = defaultdict(lambda: 1.0)

    meilleure_valeur = float('inf')
    meilleur_chemin = []
    meilleurs_mouvements = []

    for iteration in range(iterations):

        solutions = []

        for _ in range(nombre_fourmis):
            chemin, mouvements = construire_chemin(pheromones)
            valeur = evaluer(chemin)

            solutions.append((chemin, mouvements, valeur))

            if chemin[-1] == SORTIE and valeur < meilleure_valeur:
                meilleure_valeur = valeur
                meilleur_chemin = chemin[:]
                meilleurs_mouvements = mouvements[:]

        for edge in list(pheromones):
            pheromones[edge] *= (1 - evaporation)

        for chemin, mouvements, valeur in solutions:
            if chemin[-1] == SORTIE:
                depot = Q / (len(chemin) + 1)

                for i in range(len(chemin) - 1):
                    edge = (chemin[i], chemin[i + 1])
                    pheromones[edge] += depot

    return meilleur_chemin, meilleurs_mouvements, meilleure_valeur


if __name__ == "__main__":

    print("Labyrinthe_ACO")

    chemin, mouvements, valeur = ACO()

    if chemin:
        print("Meilleure valeur :", valeur)
        print("Mouvements :", mouvements)
        print("Chemin :", chemin)
        print("Sortie atteinte :", chemin[-1] == SORTIE)
    else:
        print("Aucun chemin trouve.")