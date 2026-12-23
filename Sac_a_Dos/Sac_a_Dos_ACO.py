
import random

# DONNEES DU PROBLEME
# Format : (Valeur, Poids)

OBJETS = [
    (10, 4), (4, 12), (2, 1), (1, 1), (2, 2),
    (5, 3), (8, 6), (3, 2), (7, 5), (6, 4),
    (12, 8), (9, 7), (4, 3), (15, 9), (5, 2),
    (2, 1), (11, 6), (6, 3), (8, 4), (3, 1)
]

CAPACITE_SAC = 15
N_OBJETS = len(OBJETS)


def poids_solution(solution):
    return sum(
        OBJETS[i][1]
        for i in range(N_OBJETS)
        if solution[i] == 1
    )


def valeur_solution(solution):
    return sum(
        OBJETS[i][0]
        for i in range(N_OBJETS)
        if solution[i] == 1
    )


def evaluer_sac(solution):
    poids = poids_solution(solution)
    valeur = valeur_solution(solution)

    if poids > CAPACITE_SAC:
        return valeur - (poids - CAPACITE_SAC) * 10

    return valeur


def ACO(iterations=500, nombre_fourmis=30,
        evaporation=0.3, alpha=1, beta=2):

    pheromones = [1.0] * N_OBJETS

    heuristique = [OBJETS[i][0] / OBJETS[i][1]
        for i in range(N_OBJETS)
    ]

    meilleure_solution = [0] * N_OBJETS
    meilleure_valeur = 0

    for iteration in range(iterations):

        solutions = []

        for _ in range(nombre_fourmis):

            solution = [0] * N_OBJETS
            poids = 0

            indices = list(range(N_OBJETS))
            random.shuffle(indices)

            for i in indices:

                tau = pheromones[i] ** alpha
                eta = heuristique[i] ** beta

                probabilite = tau * eta

                probabilite_choix = probabilite / (
                    probabilite + 1
                )

                if random.random() < probabilite_choix:
                    if poids + OBJETS[i][1] <= CAPACITE_SAC:
                        solution[i] = 1
                        poids += OBJETS[i][1]

            valeur = evaluer_sac(solution)
            solutions.append((solution, valeur))

            if valeur > meilleure_valeur:
                meilleure_solution = solution[:]
                meilleure_valeur = valeur

        for i in range(N_OBJETS):
            pheromones[i] *= (1 - evaporation)

        for solution, valeur in solutions:

            if valeur > 0:
                depot = valeur / 100

                for i in range(N_OBJETS):
                    if solution[i] == 1:
                        pheromones[i] += depot

    return meilleure_solution, meilleure_valeur


if __name__ == "__main__":

    print("Sac_a_Dos_ACO")

    sol, val = ACO()

    poids = poids_solution(sol)

    print("Meilleure solution :", sol)
    print("Valeur maximale :", val)
    print("Poids total :", poids, "/", CAPACITE_SAC, "kg")
    print("Solution valide :", "OUI" if poids <= CAPACITE_SAC else "NON")