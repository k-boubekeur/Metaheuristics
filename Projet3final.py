import csv
import math
import random
import time

noms = []
xs = []
ys = []

with open("algeria_20_cities_xy.csv", encoding="utf-8") as fichier:
    lecteur = csv.DictReader(fichier)
    for ligne in lecteur:
        noms.append(ligne["city"])
        xs.append(float(ligne["x_km"]))
        ys.append(float(ligne["y_km"]))

nb_villes = len(noms)
depart = noms.index("Algiers")


def distance(a, b):
    return math.sqrt((xs[a] - xs[b]) ** 2 + (ys[a] - ys[b]) ** 2)


# between 2 cities


def longueur(trajet):
    total = 0
    for i in range(len(trajet) - 1):
        total = total + distance(trajet[i], trajet[i + 1])
    return total  # longueur totale du trajet


def trajet_aleatoire():
    autres_villes = []
    for i in range(nb_villes):
        if i != depart:  # alg first
            autres_villes.append(i)
    random.shuffle(autres_villes)
    return [depart] + autres_villes + [depart]


def voisins(trajet):
    liste = []
    for i in range(1, nb_villes - 1):
        for j in range(i + 1, nb_villes):
            voisin = trajet.copy()
            voisin[i], voisin[j] = voisin[j], voisin[i]
            liste.append(voisin)
    return liste


def voisin_aleatoire(trajet):
    i, j = random.sample(range(1, nb_villes), 2)
    voisin = trajet.copy()
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin


# MÉTHODE 1 : RECHERCHE ALÉATOIRE

def recherche_aleatoire(nb_iterations=100000):
    meilleur_trajet = None
    meilleure_distance = float("inf")

    for _ in range(nb_iterations):
        trajet = trajet_aleatoire()
        d = longueur(trajet)
        if d < meilleure_distance:
            meilleure_distance = d
            meilleur_trajet = trajet

    return meilleur_trajet, meilleure_distance


# MÉTHODE 2 : RECHERCHE LOCALE (première amélioration)


def recherche_locale():
    courant = trajet_aleatoire()
    distance_courante = longueur(courant)

    ameliore = True
    while ameliore:
        ameliore = False
        for voisin in voisins(courant):
            d = longueur(voisin)
            if d < distance_courante:
                courant = voisin
                distance_courante = d
                ameliore = True
                break

    return courant, distance_courante


# MÉTHODE 3 : HILL CLIMBING

def hill_climbing():
    courant = trajet_aleatoire()
    distance_courante = longueur(courant)

    while True:

        meilleur_voisin = None
        meilleure_distance_voisin = float("inf")
        for voisin in voisins(courant):
            d = longueur(voisin)
            if d < meilleure_distance_voisin:
                meilleure_distance_voisin = d
                meilleur_voisin = voisin

        if meilleure_distance_voisin < distance_courante:
            courant = meilleur_voisin
            distance_courante = meilleure_distance_voisin
        else:
            break  # while

    return courant, distance_courante


# MÉTHODE 4 : RECUIT SIMULÉ


def recuit_simule(T_depart=500, T_fin=0.01, refroidissement=0.9999):
    courant = trajet_aleatoire()
    distance_courante = longueur(courant)

    meilleur_trajet = courant
    meilleure_distance = distance_courante

    T = T_depart
    while T > T_fin:
        voisin = voisin_aleatoire(courant)  # un random neighbor
        d = longueur(voisin)
        dE = d - distance_courante  # dE < 0 : le voisin est meilleur

        if dE < 0:
            accepte = True
        else:
            proba = math.exp(-dE / T)
            accepte = random.random() < proba

        if accepte:
            courant = voisin
            distance_courante = d
            if d < meilleure_distance:  # keep track of the best one you've met
                meilleure_distance = d
                meilleur_trajet = voisin

        T = T * refroidissement

    return meilleur_trajet, meilleure_distance


# MÉTHODE 5 : TABU SEARCH


def tabu_search(nb_iterations=1000, taille_tabou=500):
    courant = trajet_aleatoire()
    liste_tabou = [tuple(courant)]  # tuples for comparison

    meilleur_trajet = courant
    meilleure_distance = longueur(courant)

    for _ in range(nb_iterations):
        meilleur_voisin = None
        meilleure_distance_voisin = float("inf")

        for voisin in voisins(courant):  # on garde le meilleur voisin provided he wasn't already in tabu
            if tuple(voisin) in liste_tabou:
                continue
            d = longueur(voisin)
            if d < meilleure_distance_voisin:
                meilleure_distance_voisin = d
                meilleur_voisin = voisin

        courant = meilleur_voisin
        liste_tabou.append(tuple(courant))
        if len(liste_tabou) > taille_tabou:
            liste_tabou.pop(0)


        if meilleure_distance_voisin < meilleure_distance:
            meilleure_distance = meilleure_distance_voisin
            meilleur_trajet = courant

    return meilleur_trajet, meilleure_distance



# MÉTHODE 6 : ALGORITHME GÉNÉTIQUE



def distance_chromosome(chromosome):
    return longueur([depart] + chromosome + [depart])  # car on revient vers alger


def chromosome_aleatoire():
    return trajet_aleatoire()[1:-1]
    # SYNTAX SLICING ! LIKE IN POO


def selection_tournoi(population):

    candidats = random.sample(population, 3)
    return min(candidats, key=distance_chromosome)


def croisement(parent1, parent2):

    coupure = random.randint(1, len(parent1) - 1)  # we cut randomly
    enfant = parent1[:coupure]  # syntax !!!
    for ville in parent2:
        if ville not in enfant:
            enfant.append(ville)
    return enfant


def mutation(chromosome, proba_mutation=0.2):
    # avec une probabilité de 20 %, on échange 2 villes au hasard
    if random.random() < proba_mutation:
        i, j = random.sample(range(len(chromosome)), 2)
        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]


def algorithme_genetique(taille_population=100, nb_generations=300):
    population = []
    for _ in range(taille_population):
        population.append(chromosome_aleatoire())

    for _ in range(nb_generations):
        population.sort(key=distance_chromosome)

        nouvelle_population = [population[0]]
        while len(
                nouvelle_population) < taille_population:
            parent1 = selection_tournoi(population)
            parent2 = selection_tournoi(population)
            enfant = croisement(parent1, parent2)
            mutation(enfant)
            nouvelle_population.append(enfant)

        population = nouvelle_population

    population.sort(key=distance_chromosome)
    meilleur = population[0]  # we take the best of the best
    return [depart] + meilleur + [depart], distance_chromosome(meilleur)


random.seed(42)

methodes = [
    ("Recherche aléatoire", recherche_aleatoire),
    ("Recherche locale", recherche_locale),
    ("Hill climbing", hill_climbing),
    ("Recuit simulé", recuit_simule),
    ("Tabu search", tabu_search),
    ("Algorithme génétique", algorithme_genetique),
]

resultats = []
for nom, fonction in methodes:
    debut = time.time()
    trajet, d = fonction()
    duree = time.time() - debut
    resultats.append((nom, d, duree))

    print("=" * 60)
    print(nom)
    print("Distance :", round(d, 2), "km   (temps :", round(duree, 2), "s)")
    print(" -> ".join(noms[i] for i in trajet))

print()
print("=" * 60)
print("COMPARAISON (du meilleur au moins bon)")
print("=" * 60)
for nom, d, duree in sorted(resultats, key=lambda r: r[1]):
    print(f"{nom:<24} {d:>9.2f} km   {duree:>6.2f} s")