
import random

DISTANCES_TSP = [
    [0, 2, 2, 7, 5, 2, 5],
    [2, 0, 10, 4, 3, 3, 7],
    [2, 10, 0, 1, 4, 3, 4],
    [7, 4, 1, 0, 2, 15, 7],
    [5, 3, 4, 2, 0, 7, 3],
    [2, 3, 3, 15, 7, 0, 1],
    [5, 7, 4, 7, 3, 1, 0]
]

N_VILLES = len(DISTANCES_TSP)


NOMBRE_FOURMIS = 5

ALPHA = 1.0
BETA = 3.0
EVAPORATION = 0.3
Q = 100

def calculer_distance(solution):

    distance = 0

    for i in range(len(solution)):

        ville_actuelle = solution[i]
        ville_suivante = solution[(i + 1) % len(solution)]

        distance += DISTANCES_TSP[ville_actuelle][ville_suivante]

    return distance

def construire_solution(pheromones, ville_depart):

    solution = [ville_depart]

    villes_non_visitees = list(range(N_VILLES))
    villes_non_visitees.remove(ville_depart)

    ville_actuelle = ville_depart

    while villes_non_visitees:

        poids = []

        for ville in villes_non_visitees:

            tau = pheromones[ville_actuelle][ville] ** ALPHA

            eta = (1 / DISTANCES_TSP[ville_actuelle][ville]) ** BETA

            poids.append(tau * eta)

        total = sum(poids)

        probabilites = [p / total for p in poids]

        ville_suivante = random.choices(
            villes_non_visitees,
            weights=probabilites,
            k=1
        )[0]

        solution.append(ville_suivante)

        villes_non_visitees.remove(ville_suivante)

        ville_actuelle = ville_suivante

    return solution

def afficher_probabilites(solution, pheromones):

    print("\nProbabilites de selection de chaque ville :")

    villes_visitees = [solution[0]]

    for i in range(len(solution)):

        ville_actuelle = solution[i]

        ville_suivante = solution[(i + 1) % len(solution)]

        villes_candidates = [
            v for v in range(N_VILLES)
            if v not in villes_visitees
        ]

        if not villes_candidates:
            print(f"\nRetour vers la ville {solution[0]}")
            break

        poids = []

        for ville in villes_candidates:

            tau = pheromones[ville_actuelle][ville] ** ALPHA

            eta = (1 / DISTANCES_TSP[ville_actuelle][ville]) ** BETA

            poids.append(tau * eta)

        total = sum(poids)

        print(f"\nDepuis la ville {ville_actuelle} :")

        for ville, p in zip(villes_candidates, poids):

            probabilite = (p / total) * 100

            print(f"Ville {ville} : {probabilite:.2f}%")

        print(f"Ville choisie : {ville_suivante}")

        villes_visitees.append(ville_suivante)

def ACO():

    pheromones = [
        [1.0 for _ in range(N_VILLES)]
        for _ in range(N_VILLES)
    ]

    solutions = []

    villes_depart = random.sample(
        range(N_VILLES),
        NOMBRE_FOURMIS
    )

    for depart in villes_depart:

        solution = construire_solution(pheromones, depart)

        distance = calculer_distance(solution)

        solutions.append((solution, distance))

    meilleure_solution, meilleure_distance = min(
        solutions,key=lambda x: x[1]
    )

    return meilleure_solution, meilleure_distance, pheromones

if __name__ == "__main__":

    meilleure_solution, meilleure_distance, pheromones = ACO()



    circuit = meilleure_solution + [meilleure_solution[0]]

    print("Meilleur circuit :")

    print(" -> ".join(map(str, circuit)))

    print("Meilleure distance :", meilleure_distance)

    afficher_probabilites(meilleure_solution, pheromones)