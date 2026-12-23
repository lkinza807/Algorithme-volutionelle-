
import random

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

LONGUEUR_CHROMOSOME = 40

MOUVEMENTS = ['H', 'B', 'G', 'D']


def simuler_parcours(chromosome):

    x, y = DEPART
    chemin = [DEPART]

    for move in chromosome:

        nx, ny = x, y

        if move == 'H':
            nx -= 1
        elif move == 'B':
            nx += 1
        elif move == 'G':
            ny -= 1
        elif move == 'D':
            ny += 1

        if (0 <= nx < N and 0 <= ny < M
                and LABYRINTHE[nx][ny] == 0):

            x, y = nx, ny
            chemin.append((x, y))

            if (x, y) == SORTIE:
                break

    return chemin


def evaluer(chromosome):

    chemin = simuler_parcours(chromosome)
    position = chemin[-1]

    distance = (
        abs(position[0] - SORTIE[0]) +
        abs(position[1] - SORTIE[1])
    )

    penalite = len(chromosome) * 0.1

    return distance + penalite


def creer_particule():

    position = [
        random.uniform(0, 3)
        for _ in range(LONGUEUR_CHROMOSOME)
    ]

    vitesse = [
        random.uniform(-1, 1)
        for _ in range(LONGUEUR_CHROMOSOME)
    ]

    return position, vitesse


def decoder(position):

    mouvements = []

    for valeur in position:
        index = round(valeur) % 4
        mouvements.append(MOUVEMENTS[index])

    return mouvements


def PSO(nombre_particules=30, iterations=200,
        w=0.7, c1=1.5, c2=1.5):

    particules = [
        creer_particule()
        for _ in range(nombre_particules)
    ]

    pbest = []
    pbest_valeurs = []

    for position, vitesse in particules:

        valeur = evaluer(decoder(position))

        pbest.append(position[:])
        pbest_valeurs.append(valeur)

    meilleur_index = pbest_valeurs.index(min(pbest_valeurs))

    gbest = pbest[meilleur_index][:]
    gbest_valeur = pbest_valeurs[meilleur_index]

    for iteration in range(iterations):
        for i in range(nombre_particules):
            position, vitesse = particules[i]

            for j in range(LONGUEUR_CHROMOSOME):

                r1 = random.random()
                r2 = random.random()

                vitesse[j] = (
                    w * vitesse[j]
                    + c1 * r1 * (pbest[i][j] - position[j])
                    + c2 * r2 * (gbest[j] - position[j])
                )
                vitesse[j] = max(-2, min(2, vitesse[j]))

                position[j] += vitesse[j]
                position[j] = max(0, min(3, position[j]))

            valeur = evaluer(decoder(position))

            if valeur < pbest_valeurs[i]:

                pbest[i] = position[:]
                pbest_valeurs[i] = valeur

                if valeur < gbest_valeur:
                    gbest = position[:]
                    gbest_valeur = valeur

    meilleure_solution = decoder(gbest)
    meilleur_chemin = simuler_parcours(meilleure_solution)

    return meilleure_solution, meilleur_chemin, gbest_valeur


if __name__ == "__main__":

    print("Labyrinthe_PSO")

    solution, chemin, valeur = PSO()

    print("Meilleure valeur :", valeur)
    print("Sequence de mouvements :", solution)
    print("Chemin :", chemin)
    print("Sortie atteinte :", chemin[-1] == SORTIE)