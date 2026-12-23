import random
from itertools import combinations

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


def generer_options():
    options = []

    for i in range(N_UNITES):

        options_unite = []

        for combo in combinations(range(N_INTERVALLES), INTERVALLES_REQUIS[i]):
            bits = ['0'] * N_INTERVALLES
            for j in combo:
                bits[j] = '1'
            options_unite.append(''.join(bits))

        options.append(options_unite)

    return options


OPTIONS = generer_options()


def heuristique(i, option, perte_courante):
    perte = perte_courante[:]

    for j in range(N_INTERVALLES):
        if option[j] == '1':
            perte[j] += CAPACITES[i]

    reserve_min = min(
        CAPACITE_TOTALE - perte[j] - DEMANDES[j]
        for j in range(N_INTERVALLES)
    )
    return max(reserve_min + CAPACITE_TOTALE, 1e-6)


def construire_solution(pheromones, alpha, beta):

    solution = []
    perte = [0] * N_INTERVALLES
    choix = []

    for i in range(N_UNITES):

        poids = [
            (pheromones[i][k] ** alpha)
            * (heuristique(i, opt, perte) ** beta)
            for k, opt in enumerate(OPTIONS[i])
        ]

        total = sum(poids)
        r = random.uniform(0, total)
        cumul = 0
        k_choisi = len(poids) - 1

        for k, p in enumerate(poids):
            cumul += p
            if cumul >= r:
                k_choisi = k
                break

        option = OPTIONS[i][k_choisi]
        solution.append(option)
        choix.append(k_choisi)

        for j in range(N_INTERVALLES):
            if option[j] == '1':
                perte[j] += CAPACITES[i]

    return solution, choix


def ACO(nombre_fourmis=30, iterations=200,alpha=1.0, beta=2.0, rho=0.1, Q=1.0, tau0=1.0):

    pheromones = [[tau0] * len(OPTIONS[i]) for i in range(N_UNITES) ]

    meilleure_solution = None
    meilleure_valeur = float('-inf')
    meilleurs_choix = None

    for iteration in range(iterations):

        solutions_iteration = []

        for _ in range(nombre_fourmis):

            solution, choix = construire_solution(pheromones, alpha, beta)
            valeur = evaluer_maintenance(solution)

            solutions_iteration.append((solution, choix, valeur))

            if valeur > meilleure_valeur:
                meilleure_valeur = valeur
                meilleure_solution = solution
                meilleurs_choix = choix

        for i in range(N_UNITES):
            for k in range(len(OPTIONS[i])):
                pheromones[i][k] *= (1 - rho)

        for solution, choix, valeur in solutions_iteration:

            depot = Q * max(valeur + CAPACITE_TOTALE, 0) / CAPACITE_TOTALE

            for i in range(N_UNITES):
                pheromones[i][choix[i]] += depot / nombre_fourmis

        depot_elite = Q * max(meilleure_valeur + CAPACITE_TOTALE, 0) / CAPACITE_TOTALE

        for i in range(N_UNITES):
            pheromones[i][meilleurs_choix[i]] += depot_elite

    return meilleure_solution, meilleure_valeur


if __name__ == "__main__":

    print("=== MAINTENANCE - ACO ===")
    print("- Methode : Ant Colony Optimization")

    sol, val = ACO()

    print("\nSequence de maintenance :")

    for i, ligne in enumerate(sol):
        print(f"Unite {i+1} : {ligne}")

    print("Reserve minimale (MW) :", val)
    print("Solution valide :", "OUI" if valide(sol) else "NON")