
import random

DISTANCES_TSP = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5, 5, 2, 10, 2, 9],
    [2, 0, 10, 4, 14, 3, 7, 15, 8, 2, 2, 9, 10, 3, 4],
    [2, 10, 0, 1, 4, 3, 4, 3, 2, 3, 2, 1, 7, 4, 1],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4, 2, 4, 7, 1, 3],
    [15, 14, 4, 2, 0, 7, 3, 2, 2, 7, 8, 6, 8, 2, 5],
    [2, 3, 3, 15, 7, 0, 1, 7, 2, 10, 3, 5, 7, 3, 1],
    [5, 7, 4, 7, 3, 1, 0, 2, 1, 3, 6, 2, 4, 10, 7],
    [7, 15, 3, 7, 2, 7, 2, 0, 1, 4, 2, 9, 4, 7, 7],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 2, 3, 5, 7, 1, 5],
    [5, 2, 3, 4, 7, 10, 3, 4, 2, 0, 8, 10, 15, 7, 1],
    [5, 2, 2, 2, 8, 3, 6, 2, 3, 8, 0, 7, 8, 5, 6],
    [2, 9, 1, 4, 6, 5, 2, 9, 5, 10, 7, 0, 6, 10, 6],
    [10, 10, 7, 7, 8, 7, 4, 4, 7, 15, 8, 6, 0, 1, 9],
    [2, 3, 4, 1, 2, 3, 10, 7, 1, 7, 5, 10, 1, 0, 4],
    [9, 4, 1, 3, 5, 1, 7, 7, 5, 1, 6, 6, 9, 4, 0]
]

N_VILLES = len(DISTANCES_TSP)


def calculer_distance(solution):

    distance = 0

    for i in range(len(solution)):

        distance += DISTANCES_TSP[
            solution[i]
        ][
            solution[(i + 1) % len(solution)]
        ]

    return distance


def generer_solution():

    solution = list(range(N_VILLES))
    random.shuffle(solution)

    return solution


def echanger_positions(solution):

    voisin = solution[:]

    i, j = random.sample(range(N_VILLES), 2)

    voisin[i], voisin[j] = voisin[j], voisin[i]

    return voisin


def rapprocher(solution, cible, probabilite):

    nouvelle = solution[:]

    if random.random() < probabilite:

        i, j = sorted(random.sample(range(N_VILLES), 2))

        segment = cible[i:j + 1]

        reste = [
            ville for ville in nouvelle
            if ville not in segment
        ]

        nouvelle = (
            reste[:i] + segment + reste[i:]
        )

    return nouvelle


def PSO(nombre_particules=40, iterations=500):

    particules = []

    for _ in range(nombre_particules):

        position = generer_solution()

        particules.append({
            'position': position,
            'pbest': position[:],
            'pbest_distance': calculer_distance(position)
        })

    meilleure_particule = min(
        particules,
        key=lambda p: p['pbest_distance']
    )

    gbest = meilleure_particule['pbest'][:]
    gbest_distance = calculer_distance(gbest)

    for iteration in range(iterations):

        for p in particules:

            position = p['position']

            position = rapprocher(
                position,
                p['pbest'],
                0.4
            )

            position = rapprocher(
                position,
                gbest,
                0.5
            )

            if random.random() < 0.3:
                position = echanger_positions(position)

            distance = calculer_distance(position)

            p['position'] = position[:]

            if distance < p['pbest_distance']:

                p['pbest'] = position[:]
                p['pbest_distance'] = distance

            if distance < gbest_distance:

                gbest = position[:]
                gbest_distance = distance

    return gbest, gbest_distance


if __name__ == "__main__":

    print("TSP_PSO")

    sol, dist = PSO()

    print("Meilleure solution :", sol)
    print("Distance minimale :", dist)
    print("Circuit :", sol + [sol[0]])