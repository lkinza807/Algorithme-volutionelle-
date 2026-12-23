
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


def evaluer_sac(solution):

    poids = poids_solution(solution)

    valeur = sum(
        OBJETS[i][0]
        for i in range(N_OBJETS)
        if solution[i] == 1
    )

    if poids > CAPACITE_SAC:
        depassement = poids - CAPACITE_SAC
        return valeur - depassement * 10

    return valeur


def decoder(position):
    solution = []

    for x in position:
        probabilite = 1 / (1 + pow(2.71828, -x))

        if random.random() < probabilite:
            solution.append(1)
        else:
            solution.append(0)

    return solution


def PSO(nombre_particules=30, iterations=500,
        w=0.7, c1=1.5, c2=1.5):

    particules = []

    for _ in range(nombre_particules):

        position = [
            random.uniform(-2, 2)
            for _ in range(N_OBJETS)
        ]

        vitesse = [
            random.uniform(-1, 1)
            for _ in range(N_OBJETS)
        ]

        solution = decoder(position)

        particules.append({
            'position': position,
            'vitesse': vitesse,
            'pbest': position[:],
            'pbest_valeur': evaluer_sac(solution)
        })

    gbest = None
    gbest_valeur = float('-inf')

    for p in particules:

        sol = decoder(p['position'])
        valeur = evaluer_sac(sol)

        if valeur > gbest_valeur:
            gbest_valeur = valeur
            gbest = p['position'][:]

    for iteration in range(iterations):

        for p in particules:

            position = p['position']
            vitesse = p['vitesse']

            for i in range(N_OBJETS):

                r1 = random.random()
                r2 = random.random()

                vitesse[i] = (
                    w * vitesse[i]
                    + c1 * r1 * (p['pbest'][i] - position[i])
                    + c2 * r2 * (gbest[i] - position[i])
                )

                vitesse[i] = max(-4, min(4, vitesse[i]))

                position[i] += vitesse[i]

                position[i] = max(-6, min(6, position[i]))

            solution = decoder(position)
            valeur = evaluer_sac(solution)

            if valeur > p['pbest_valeur']:

                p['pbest'] = position[:]
                p['pbest_valeur'] = valeur

            if valeur > gbest_valeur:

                gbest = position[:]
                gbest_valeur = valeur

    meilleure_solution = decoder(gbest)

    while poids_solution(meilleure_solution) > CAPACITE_SAC:

        objets_selectionnes = [
            i for i in range(N_OBJETS)
            if meilleure_solution[i] == 1
        ]

        indice = min(
            objets_selectionnes,
            key=lambda i: OBJETS[i][0] / OBJETS[i][1]
        )

        meilleure_solution[indice] = 0

    meilleure_valeur = evaluer_sac(meilleure_solution)

    return meilleure_solution, meilleure_valeur


if __name__ == "__main__":

    print("Sac_a_Dos_PSO")

    sol, val = PSO()

    poids = poids_solution(sol)

    print("Meilleure solution :", sol)
    print("Valeur maximale :", val)
    print("Poids total :", poids, "/", CAPACITE_SAC, "kg")
    print("Solution valide :", "OUI" if poids <= CAPACITE_SAC else "NON")