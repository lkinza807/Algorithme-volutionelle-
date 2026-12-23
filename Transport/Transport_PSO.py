
import random


COUTS = [
    [5, 3, 4],
    [6, 7, 2]
]

OFFRES = [8, 9]
DEMANDES = [4, 5, 8]

N_DEPOTS = len(OFFRES)
N_MAGASINS = len(DEMANDES)


def decoder(solution):
    return [
        solution[0:3],
        solution[3:6]
    ]


def evaluer_transport(solution):

    mat = decoder(solution)

    for i in range(N_DEPOTS):
        if sum(mat[i]) != OFFRES[i]:
            return float('inf')

    for j in range(N_MAGASINS):
        if sum(mat[i][j] for i in range(N_DEPOTS)) != DEMANDES[j]:
            return float('inf')

    cout = 0

    for i in range(N_DEPOTS):
        for j in range(N_MAGASINS):
            cout += mat[i][j] * COUTS[i][j]

    return cout


def generer_solution_initiale():

    offre = OFFRES[:]
    demande = DEMANDES[:]

    mat = [[0] * N_MAGASINS for _ in range(N_DEPOTS)]

    magasins = list(range(N_MAGASINS))
    random.shuffle(magasins)

    for j in magasins:

        reste = demande[j]

        while reste > 0:

            disponibles = [
                i for i in range(N_DEPOTS)
                if offre[i] > 0
            ]

            i = random.choice(disponibles)

            q = random.randint(
                1,
                min(offre[i], reste)
            )

            mat[i][j] += q
            offre[i] -= q
            reste -= q

    return mat[0] + mat[1]


def reparer(solution):

    mat = decoder(solution)

    for _ in range(30):

        i = random.randrange(N_DEPOTS)
        j = random.randrange(N_DEPOTS)

        if i == j:
            continue

        a = random.randrange(N_MAGASINS)
        b = random.randrange(N_MAGASINS)

        if a == b:
            continue

        delta = random.randint(-2, 2)

        if mat[i][a] + delta < 0:
            continue

        if mat[i][b] - delta < 0:
            continue

        if mat[j][a] - delta < 0:
            continue

        if mat[j][b] + delta < 0:
            continue

        mat[i][a] += delta
        mat[i][b] -= delta
        mat[j][a] -= delta
        mat[j][b] += delta

    return mat[0] + mat[1]


def PSO(nombre_particules=40, iterations=500,
        w=0.7, c1=1.5, c2=1.5):

    particules = []

    for _ in range(nombre_particules):

        position = generer_solution_initiale()

        particules.append({
            'position': position,
            'pbest': position[:],
            'pbest_valeur': evaluer_transport(position)
        })

    meilleure_particule = min(particules,key=lambda p: p['pbest_valeur'])

    gbest = meilleure_particule['pbest'][:]
    gbest_valeur = meilleure_particule['pbest_valeur']

    for iteration in range(iterations):

        for p in particules:

            position = p['position']

            nouvelle_position = position[:]

            for k in range(6):

                r1 = random.random()
                r2 = random.random()

                if r1 < 0.3:
                    nouvelle_position[k] = p['pbest'][k]

                if r2 < 0.3:
                    nouvelle_position[k] = gbest[k]

            nouvelle_position = reparer(nouvelle_position)

            valeur = evaluer_transport(nouvelle_position)

            p['position'] = nouvelle_position[:]

            if valeur < p['pbest_valeur']:

                p['pbest'] = nouvelle_position[:]
                p['pbest_valeur'] = valeur

            if valeur < gbest_valeur:

                gbest = nouvelle_position[:]
                gbest_valeur = valeur

            if random.random() < 0.1:
                p['position'] = generer_solution_initiale()

    return decoder(gbest), gbest_valeur


if __name__ == "__main__":

    print("Transport_PSO")

    sol, cout = PSO()

    print("Matrice d'allocation (D1, D2) :")
    for ligne in sol:
        print(ligne)

    print("Cout total minimal :", cout)