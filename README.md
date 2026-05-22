==============================================================================
RAPPORT DE RECHERCHE SCIENTIFIQUE ET TECHNIQUE
PROJET : HEURISTIQUE D'OPTIMISATION SPATIALE PAR MULTI-VORTEX (HOSMV)
AUTEUR : [yassine] [El kaouini]
DATE : Mai 2026
CLASSIFICATION : Géométrie Algorithmique / Optimisation Combinatoire (TSP)
==============================================================================

------------------------------------------------------------------------------
1. INTRODUCTION ET POSITIONNEMENT DU PROBLÈME
------------------------------------------------------------------------------
Le Problème du Voyageur de Commerce (TSP) consiste à trouver le chemin le plus 
court reliant un ensemble de n points avant de revenir au point de départ. 
Lorsque ces points sont modélisés à la surface de la Terre, deux obstacles 
majeurs se dressent :

1. L'explosion combinatoire : Pour n villes, le nombre de chemins uniques 
   possibles est de n! (factorielle n). Pour n = 200, ce nombre dépasse les 
   capacités de calcul de tous les superordinateurs de l'humanité. Le problème 
   est classé NP-complet.
2. La courbure terrestre : Les calculs en ligne droite (géométrie plane ou 
   Pythagore 3D standard) passent à travers la croûte terrestre. Le trajet 
   doit obligatoirement épouser la rotondité de la Terre.

L'Heuristique d'Optimisation Spatiale par Multi-Vortex (HOSMV) résout ces 
problèmes en plongeant les coordonnées physiques dans un système de forces 
fluides virtuelles. En modélisant 4 vortex orthogonaux à la surface du globe, 
chaque ville reçoit une empreinte temporelle 4D. Le tri de ces empreintes permet 
de tracer un vecteur courbe d'une fluidité parfaite, éliminant les pires 
aberrations géométriques du marché.

------------------------------------------------------------------------------
2. FORMALISATION MATHÉMATIQUE COMPLETE
------------------------------------------------------------------------------

2.1 Conversion Tridimensionnelle Initiale
Chaque ville i est initialement localisée par ses coordonnées géographiques :
- Sa latitude (phi_i) en radians, comprise entre -pi/2 et pi/2.
- Sa longitude (theta_i) en radians, comprise entre -pi et pi.

Pour intégrer le rayon de la Terre (R = 6371 km), les coordonnées sphériques 
sont projetées dans un repère cartésien orthonormé 3D (x, y, z) :
  x_i = R * Cos(phi_i) * Cos(theta_i)
  y_i = R * Cos(phi_i) * Sin(theta_i)
  z_i = R * Sin(phi_i)

2.2 Modélisation Algébrique des 4 Vortex Orthogonaux
Quatre centres d'aspiration (les vortex) sont positionnés aux extrémités 
géométriques de la sphère :
- Vortex Nord (N) : localisé au pôle Nord géographique.
- Vortex Sud (S) : localisé au pôle Sud géographique.
- Vortex Est (E)  : localisé sur l'Équateur à +90° de longitude.
- Vortex Ouest (W): localisé sur l'Équateur à -90° de longitude.

Le mouvement d'une particule dans un vortex combine une vitesse d'aspiration 
linéaire (V) vers son centre et une vitesse de rotation angulaire (w) autour 
de son axe. Le temps t mis par le flux pour atteindre une coordonnée décrit 
une spirale logarithmique.

Pour chaque ville i, on calcule son vecteur de signature temporelle 4D 
T_i = (t_Ni, t_Si, t_Ei, t_Wi) via les équations de champ de forces suivantes :

1. Équation du Vortex Nord (N) :
   t_Ni = ((pi/2 - phi_i) / V) + ((theta_i mod 2pi) / w)

2. Équation du Vortex Sud (S) :
   t_Si = ((pi/2 + phi_i) / V) + ((theta_i mod 2pi) / w)

3. Équation du Vortex Est (E) :
   L'axe de rotation est décalé. On calcule la distance angulaire (dist_E) 
   séparant la ville du centre Est :
   dist_Ei = Acos(Cos(phi_i) * Cos(theta_i - pi/2))
   t_Ei = (dist_Ei / V) + (((theta_i - pi/2) mod 2pi) / w)

4. Équation du Vortex Ouest (W) :
   L'axe de rotation est décalé. On calcule la distance angulaire (dist_W) 
   séparant la ville du centre Ouest :
   dist_Wi = Acos(Cos(phi_i) * Cos(theta_i + pi/2))
   t_Wi = (dist_Wi / V) + (((theta_i + pi/2) mod 2pi) / w)

2.3 Métrique de Proximité Fluidique (Théorème de Pythagore en 4D)
L'originalité de l'approche réside dans l'abandon de la distance métrique 
classique lors de la phase de tri. Pour savoir si deux villes A et B doivent 
se suivre dans la trajectoire, l'algorithme calcule l'écart de comportement 
de leurs signatures temporelles.

On applique le théorème de Pythagore généralisé dans l'espace virtuel 4D :
  Delta_T(A, B) = Sqrt( (t_NB - t_NA)^2 + (t_SB - t_SA)^2 + (t_EB - t_EA)^2 + (t_WB - t_WA)^2 )

L'ordre de la séquence optimale est déterminé en minimisant de proche en proche 
la valeur de Delta_T. Grâce à l'orthogonalité des 4 vortex, la rupture de 
continuité d'un pôle est corrigée par les pôles transversaux, garantissant 
une trajectoire courbe stable.

2.4 Calcul de la Longueur Réelle de l'Arc de Courbe (SLERP)
Une fois la séquence triée obtenue, la distance physique réelle consommée par le 
vecteur courbe est calculée en sommant les arcs de grand cercle (géodésiques) 
séparant chaque ville de la séquence. 

Pour deux vecteurs positions 3D successifs P1 et P2, l'angle au centre (omega) 
est extrait par le produit scalaire :
  Cos(omega) = (P1 . P2) / R^2
  Distance(P1, P2) = R * Acos(Cos(omega))
