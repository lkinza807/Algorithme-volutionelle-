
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

    cout_total = 0

    for i in range(N_DEPOTS):
        for j in range(N_MAGASINS):
            cout_total += mat[i][j] * COUTS[i][j]

    return cout_total


def generer_solution_initiale():

    offre_restante = OFFRES[:]
    demande_restante = DEMANDES[:]

    solution = [[0] * N_MAGASINS for _ in range(N_DEPOTS)]

    magasins = list(range(N_MAGASINS))
    random.shuffle(magasins)

    for j in magasins:

        quantite = demande_restante[j]

        while quantite > 0:

            depots_disponibles = [
                i for i in range(N_DEPOTS)
                if offre_restante[i] > 0
            ]

            i = random.choice(depots_disponibles)

            q = random.randint(
                1,
                min(offre_restante[i], quantite)
            )

            solution[i][j] += q
            offre_restante[i] -= q
            quantite -= q

    return solution[0] + solution[1]


def generer_voisins(solution):

    voisins = []

    for i in range(N_DEPOTS):
        for j in range(N_DEPOTS):

            if i == j:
                continue

            for a in range(N_MAGASINS):
                for b in range(a + 1, N_MAGASINS):

                    mat = decoder(solution)

                    if mat[i][a] > 0 and mat[j][b] > 0:

                        voisin = [
                            ligne[:] for ligne in mat
                        ]

                        voisin[i][a] -= 1
                        voisin[i][b] += 1
                        voisin[j][b] -= 1
                        voisin[j][a] += 1

                        sol = voisin[0] + voisin[1]

                        voisins.append(sol)

    return voisins


def ACO(iterations=500, nombre_fourmis=40,
        evaporation=0.3, alpha=1, beta=2, Q=100):

    pheromones = [
        [1.0] * N_MAGASINS
        for _ in range(N_DEPOTS)
    ]

    meilleure_solution = generer_solution_initiale()
    meilleure_valeur = evaluer_transport(meilleure_solution)

    for iteration in range(iterations):

        solutions = []

        for _ in range(nombre_fourmis):

            solution = generer_solution_initiale()
            valeur = evaluer_transport(solution)

            solutions.append((solution, valeur))

            if valeur < meilleure_valeur:
                meilleure_solution = solution[:]
                meilleure_valeur = valeur

        for i in range(N_DEPOTS):
            for j in range(N_MAGASINS):
                pheromones[i][j] *= (1 - evaporation)

        for solution, valeur in solutions:

            mat = decoder(solution)

            depot = Q / (1 + valeur)

            for i in range(N_DEPOTS):
                for j in range(N_MAGASINS):

                    if mat[i][j] > 0:
                        pheromones[i][j] += depot * mat[i][j]

        for i in range(N_DEPOTS):
            for j in range(N_MAGASINS):
                pheromones[i][j] = max(
                    0.01, min(100, pheromones[i][j])
                )

    return decoder(meilleure_solution), meilleure_valeur


if __name__ == "__main__":

    print("Transport_ACO")

    sol, cout = ACO()

    print("Matrice d'allocation (D1, D2) :")
    for ligne in sol:
        print(ligne)

    print("Cout total minimal :", cout)