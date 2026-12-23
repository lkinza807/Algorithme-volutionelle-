
import random

# DONNEES DU PROBLEME

CAPACITES = [20, 15, 35, 40, 15, 15, 10]
INTERVALLES_REQUIS = [2, 2, 1, 1, 1, 1, 1]
DEMANDES = [80, 90, 65, 70]

CAPACITE_TOTALE = sum(CAPACITES)
N_UNITES = len(CAPACITES)
N_INTERVALLES = 4


def evaluer_maintenance(solution):

    perte = [0, 0, 0, 0]

    for i in range(N_UNITES):
        for j in range(N_INTERVALLES):
            if solution[i][j] == '1':
                perte[j] += CAPACITES[i]

    reserves = [
        CAPACITE_TOTALE - perte[j] - DEMANDES[j]
        for j in range(N_INTERVALLES)
    ]

    return min(reserves)


def valide(solution):

    return all(
        solution[i].count('1') == INTERVALLES_REQUIS[i]
        for i in range(N_UNITES)
    )


def generer_position():

    return [
        [random.uniform(-2, 2) for _ in range(N_INTERVALLES)]
        for _ in range(N_UNITES)
    ]


def decoder(position):

    solution = []

    for i in range(N_UNITES):

        scores = sorted(
            range(N_INTERVALLES),
            key=lambda j: position[i][j],
            reverse=True
        )

        bits = ['0'] * N_INTERVALLES

        for j in scores[:INTERVALLES_REQUIS[i]]:
            bits[j] = '1'

        solution.append(''.join(bits))

    return solution


def PSO(nombre_particules=40, iterations=300,
        w=0.7, c1=1.5, c2=1.5):

    particules = []

    for _ in range(nombre_particules):

        position = generer_position()

        vitesse = [
            [random.uniform(-1, 1) for _ in range(N_INTERVALLES)]
            for _ in range(N_UNITES)
        ]

        solution = decoder(position)

        particules.append({
            'position': position,
            'vitesse': vitesse,
            'pbest': [ligne[:] for ligne in position],
            'pbest_valeur': evaluer_maintenance(solution)
        })

    meilleure_particule = max(
        particules,
        key=lambda p: p['pbest_valeur']
    )

    gbest = [
        ligne[:] for ligne in meilleure_particule['pbest']
    ]

    gbest_valeur = meilleure_particule['pbest_valeur']

    for iteration in range(iterations):

        for p in particules:

            position = p['position']
            vitesse = p['vitesse']

            for i in range(N_UNITES):
                for j in range(N_INTERVALLES):

                    r1 = random.random()
                    r2 = random.random()

                    vitesse[i][j] = (
                        w * vitesse[i][j]
                        + c1 * r1 * (
                            p['pbest'][i][j] - position[i][j]
                        )
                        + c2 * r2 * (
                            gbest[i][j] - position[i][j]
                        )
                    )

                    vitesse[i][j] = max(
                        -2, min(2, vitesse[i][j])
                    )

                    position[i][j] += vitesse[i][j]

            solution = decoder(position)
            valeur = evaluer_maintenance(solution)

            if valeur > p['pbest_valeur']:

                p['pbest'] = [
                    ligne[:] for ligne in position
                ]

                p['pbest_valeur'] = valeur

            if valeur > gbest_valeur:

                gbest = [
                    ligne[:] for ligne in position
                ]

                gbest_valeur = valeur

    meilleure_solution = decoder(gbest)

    return meilleure_solution, evaluer_maintenance(meilleure_solution)


if __name__ == "__main__":

    print("Cedule_PSO")
    print("- Methode : Particle Swarm Optimization")

    sol, val = PSO()

    print("\nSequence de maintenance :")

    for i, ligne in enumerate(sol):
        print(f"Unite {i+1} : {ligne}")

    print("Reserve minimale (MW) :", val)
    print("Solution valide :", "OUI" if valide(sol) else "NON")