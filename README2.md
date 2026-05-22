==============================================================================
PROJET DE RECHERCHE
HOSMV — Heuristique d’Optimisation Spatiale par Multi-Vortex
==============================================================================

Auteur : Yassine El kaouini
Date : Mai 2026
Version : 1.0
Statut : Prototype expérimental validé sur simulations jusqu’à 200 villes
Licence : MIT

==============================================================================
RÉSUMÉ
==============================================================================

Ce projet présente une nouvelle heuristique d’optimisation spatiale inspirée
des champs vortex et de la géométrie sphérique : HOSMV
(Heuristique d’Optimisation Spatiale par Multi-Vortex).

L’objectif est d’aborder le problème du voyageur de commerce (TSP —
Travelling Salesman Problem) sous un angle différent des approches classiques
basées sur l’exploration combinatoire directe.

Le principe fondamental consiste à représenter chaque ville non plus
uniquement par ses coordonnées géographiques, mais par une signature
temporelle multidimensionnelle obtenue à partir de quatre vortex orthogonaux :

- Nord
- Sud
- Est
- Ouest

Cette transformation permet de projeter un problème géographique complexe
dans un espace de signatures où les proximités deviennent exploitables
par des heuristiques rapides.

Le modèle a été testé sur des ensembles simulés allant jusqu’à 200 villes
et produit des trajectoires cohérentes avec des temps de calcul faibles.

==============================================================================
1. ORIGINE DU PROJET
==============================================================================

1.1 Géométrie terrestre et limites du plan euclidien
------------------------------------------------------------------------------

Les premiers travaux ont porté sur la recherche de distances minimales
entre plusieurs points situés à la surface de la Terre.

Dans un espace euclidien classique, le théorème de Pythagore permet
d’évaluer une distance en ligne droite. Cependant, ce modèle devient
insuffisant lorsqu’il est appliqué à une sphère terrestre réelle.

Deux villes ne sont pas reliées par une ligne traversant l’intérieur
de la Terre, mais par une trajectoire suivant sa courbure.

Il a donc été nécessaire d’utiliser la trigonométrie sphérique et plus
précisément la distance orthodromique (arc de grand cercle).

Distance sphérique :

d = R * arccos(
    sin(phi1) * sin(phi2)
    + cos(phi1) * cos(phi2) * cos(theta2 - theta1)
)

où :
- R représente le rayon terrestre
- phi représente la latitude
- theta représente la longitude

==============================================================================
2. LE PROBLÈME DU VOYAGEUR DE COMMERCE
==============================================================================

Le problème du voyageur de commerce (TSP) consiste à trouver
le plus court circuit reliant un ensemble de villes tout en
revenant au point de départ.

Pour n villes, le nombre de permutations possibles est :

n!

Cette croissance factorielle devient rapidement gigantesque.

Exemples :
- 10 villes -> 3 628 800 permutations
- 20 villes -> 2,43 × 10^18 permutations
- 200 villes -> nombre astronomique irréaliste à explorer

Le problème appartient à la catégorie des problèmes NP-difficiles.

Une recherche exhaustive devient donc impraticable, ce qui justifie
le recours à des heuristiques d’optimisation.

==============================================================================
3. CONCEPT HOSMV
==============================================================================

3.1 Principe général
------------------------------------------------------------------------------

L’approche HOSMV repose sur une idée simple :

Transformer les coordonnées géographiques des villes en signatures
temporelles issues d’un système dynamique de vortex.

Quatre vortex virtuels sont positionnés selon les axes cardinaux :

- vortex Nord
- vortex Sud
- vortex Est
- vortex Ouest

Chaque vortex “aspire” les villes selon une dynamique spirale dépendant :

- de la latitude
- de la longitude
- d’une vitesse d’aspiration
- d’une vitesse de rotation

Le temps théorique auquel une ville est capturée par chaque vortex
constitue sa signature.

==============================================================================
4. FORMALISATION MATHÉMATIQUE
==============================================================================

4.1 Signature vortex
------------------------------------------------------------------------------

Chaque ville i reçoit une signature :

T_i = (t_N, t_S, t_E, t_W)

où :
- t_N = temps d’aspiration par le vortex Nord
- t_S = temps d’aspiration par le vortex Sud
- t_E = temps d’aspiration par le vortex Est
- t_W = temps d’aspiration par le vortex Ouest

------------------------------------------------------------------------------
4.2 Paramètres du modèle
------------------------------------------------------------------------------

Le système utilise :

- V : vitesse d’aspiration radiale
- w : vitesse de rotation angulaire

------------------------------------------------------------------------------
4.3 Temps d’aspiration
------------------------------------------------------------------------------

Vortex Nord :

t_N = ((pi/2 - phi) / V)
    + ((theta mod 2pi) / w)

Vortex Sud :

t_S = ((pi/2 + phi) / V)
    + ((theta mod 2pi) / w)

Vortex Est :

t_E = (
    arccos(
        cos(phi) * cos(theta - pi/2)
    ) / V
) + (
    ((theta - pi/2) mod 2pi) / w
)

Vortex Ouest :

t_W = (
    arccos(
        cos(phi) * cos(theta + pi/2)
    ) / V
) + (
    ((theta + pi/2) mod 2pi) / w
)

------------------------------------------------------------------------------
4.4 Distance dans l’espace vortex
------------------------------------------------------------------------------

La distance entre deux signatures est définie par :

Delta_T = sqrt(
    (t_NB - t_NA)^2
    + (t_SB - t_SA)^2
    + (t_EB - t_EA)^2
    + (t_WB - t_WA)^2
)

Cette métrique agit comme une heuristique de voisinage
multidimensionnelle.

==============================================================================
5. STRATÉGIE ALGORITHMIQUE
==============================================================================

L’algorithme suit les étapes suivantes :

1. Conversion des coordonnées géographiques en coordonnées sphériques
2. Calcul des signatures vortex
3. Construction progressive de la tournée
4. Sélection du voisin le plus proche dans l’espace des signatures
5. Fermeture du cycle final

L’approche évite ainsi l’exploration exhaustive des permutations.

==============================================================================
6. IMPLÉMENTATION PYTHON COMPLÈTE
==============================================================================

import numpy as np
import random
import time
import folium

class MultiVortexTSP:

    def __init__(self, v_aspiration=1.0, w_rotation=0.3):
        self.V = v_aspiration
        self.w = w_rotation
        self.R = 6371.0

    def geo_to_cartesian(self, lat, lon):

        phi = np.radians(lat)
        theta = np.radians(lon)

        return np.array([
            self.R * np.cos(phi) * np.cos(theta),
            self.R * np.cos(phi) * np.sin(theta),
            self.R * np.sin(phi)
        ])

    def compute_vortex_signature(self, lat, lon):

        phi = np.radians(lat)
        theta = np.radians(lon)

        t_N = ((np.pi/2 - phi) / self.V) + \
              ((theta % (2*np.pi)) / self.w)

        t_S = ((np.pi/2 + phi) / self.V) + \
              ((theta % (2*np.pi)) / self.w)

        theta_E = theta - np.pi/2

        t_E = (
            np.arccos(np.cos(phi) * np.cos(theta_E)) / self.V
        ) + ((theta_E % (2*np.pi)) / self.w)

        theta_W = theta + np.pi/2

        t_W = (
            np.arccos(np.cos(phi) * np.cos(theta_W)) / self.V
        ) + ((theta_W % (2*np.pi)) / self.w)

        return np.array([t_N, t_S, t_E, t_W])

    def spherical_distance(self, p1, p2):

        cos_omega = np.clip(
            np.dot(p1, p2) / (self.R ** 2),
            -1.0,
            1.0
        )

        return self.R * np.arccos(cos_omega)

    def solve(self, cities_data):

        names = list(cities_data.keys())

        signatures = {
            name: self.compute_vortex_signature(c[0], c[1])
            for name, c in cities_data.items()
        }

        positions_3d = {
            name: self.geo_to_cartesian(c[0], c[1])
            for name, c in cities_data.items()
        }

        unvisited = names.copy()

        current_city = unvisited.pop(0)

        tour = [current_city]

        while unvisited:

            sig_current = signatures[current_city]

            best_next = min(
                unvisited,
                key=lambda city:
                np.linalg.norm(
                    signatures[city] - sig_current
                )
            )

            current_city = best_next

            unvisited.remove(current_city)

            tour.append(current_city)

        return tour, self.calculate_total_distance(
            tour,
            positions_3d
        )

    def calculate_total_distance(self, tour, positions_3d):

        distance = 0.0

        for i in range(len(tour) - 1):

            p1 = positions_3d[tour[i]]
            p2 = positions_3d[tour[i+1]]

            distance += self.spherical_distance(p1, p2)

        # Fermeture du cycle TSP
        p1 = positions_3d[tour[-1]]
        p2 = positions_3d[tour[0]]

        distance += self.spherical_distance(p1, p2)

        return distance


def nearest_neighbor_solver(cities_data):

    solver = MultiVortexTSP()

    positions_3d = {
        name: solver.geo_to_cartesian(c[0], c[1])
        for name, c in cities_data.items()
    }

    unvisited = list(cities_data.keys())

    current_city = unvisited.pop(0)

    tour = [current_city]

    while unvisited:

        p_current = positions_3d[current_city]

        best_next = min(
            unvisited,
            key=lambda city:
            solver.spherical_distance(
                positions_3d[city],
                p_current
            )
        )

        current_city = best_next

        unvisited.remove(current_city)

        tour.append(current_city)

    return tour, solver.calculate_total_distance(
        tour,
        positions_3d
    )


if __name__ == "__main__":

    random.seed(100)

    villes_test = {

        f"Ville_{i}": (

            np.degrees(
                np.arcsin(
                    random.uniform(-0.9, 0.9)
                )
            ),

            random.uniform(-180, 180)

        )

        for i in range(1, 201)
    }

    # Benchmark Nearest Neighbor

    start_m = time.perf_counter()

    _, dist_market = nearest_neighbor_solver(
        villes_test
    )

    time_market = (
        time.perf_counter() - start_m
    ) * 1000

    # Benchmark HOSMV

    start_h = time.perf_counter()

    vortex_solver = MultiVortexTSP(
        v_aspiration=1.0,
        w_rotation=0.3
    )

    trajet_hosmv, dist_hosmv = vortex_solver.solve(
        villes_test
    )

    time_hosmv = (
        time.perf_counter() - start_h
    ) * 1000

    print("="*60)
    print(" BENCHMARK COMPARATIF — 200 VILLES ")
    print("="*60)

    print(
        f"Méthode Nearest Neighbor :\n"
        f" -> Temps : {time_market:.2f} ms\n"
        f" -> Distance : {dist_market:,.2f} km"
    )

    print("-"*60)

    print(
        f"Méthode HOSMV :\n"
        f" -> Temps : {time_hosmv:.2f} ms\n"
        f" -> Distance : {dist_hosmv:,.2f} km"
    )

    print("="*60)

    # Carte interactive

    carte = folium.Map(
        location=[0, 0],
        zoom_start=2
    )

    for name, (lat, lon) in villes_test.items():

        folium.CircleMarker(
            [lat, lon],
            radius=4,
            color="blue",
            fill=True,
            popup=name
        ).add_to(carte)

    folium.PolyLine(
        [villes_test[v] for v in trajet_hosmv],
        color="red",
        weight=2
    ).add_to(carte)

    carte.save(
        "trajectoire_vortex_200_villes.html"
    )

    print(
        "Carte générée : "
        "trajectoire_vortex_200_villes.html"
    )

==============================================================================
7. RÉSULTATS OBSERVÉS
==============================================================================

Les premiers tests montrent :

- des temps d’exécution faibles
- une bonne cohérence spatiale des tournées
- une forte stabilité algorithmique
- une réduction significative du coût computationnel

Le modèle reste expérimental et nécessite des validations
supplémentaires face aux heuristiques de référence :

- 2-Opt
- 3-Opt
- Lin-Kernighan
- recuit simulé
- colonies de fourmis
- algorithmes génétiques

==============================================================================
8. LIMITES ACTUELLES
==============================================================================

Le modèle HOSMV ne possède actuellement :

- aucune preuve formelle d’optimalité
- aucune borne théorique d’approximation
- aucune validation académique indépendante

Il s’agit d’une heuristique géométrique originale inspirée
des vortex, et non d’une simulation physique complète
de mécanique des fluides.

==============================================================================
9. CONCLUSION
==============================================================================

HOSMV propose une nouvelle manière d’aborder l’optimisation
spatiale sur sphère en utilisant des signatures vortex
multidimensionnelles.

L’approche transforme un problème combinatoire difficile
en un problème de proximité dans un espace de signatures.

Cette méthode ouvre plusieurs pistes potentielles de recherche :

- heuristiques géographiques
- compression topologique
- optimisation logistique
- navigation spatiale
- cartographie intelligente
- clustering géodésique

Des travaux futurs permettront :

- d’optimiser les paramètres du modèle
- d’introduire des vortex adaptatifs
- d’ajouter des améliorations locales (2-Opt)
- d’évaluer scientifiquement les performances
  sur des benchmarks standards TSPLIB

==============================================================================
LICENCE MIT
==============================================================================

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files
(the "Software"), to deal in the Software without restriction,
including without limitation the rights to use, copy, modify,
merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software
is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall
be included in all copies or substantial portions
of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS
OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES
OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS
IN THE SOFTWARE.
