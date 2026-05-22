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
        
        t_N = ((np.pi/2 - phi) / self.V) + ((theta % (2 * np.pi)) / self.w)
        t_S = ((np.pi/2 + phi) / self.V) + ((theta % (2 * np.pi)) / self.w)
        
        theta_E = theta - np.pi/2
        dist_E = np.arccos(np.cos(phi) * np.cos(theta_E))
        t_E = (dist_E / self.V) + ((theta_E % (2 * np.pi)) / self.w)
        
        theta_W = theta + np.pi/2
        dist_W = np.arccos(np.cos(phi) * np.cos(theta_W))
        t_W = (dist_W / self.V) + ((theta_W % (2 * np.pi)) / self.w)
        
        return np.array([t_N, t_S, t_E, t_W])

    def solve(self, cities_data):
        names = list(cities_data.keys())
        signatures = {name: self.compute_vortex_signature(c, c) for name, c in cities_data.items()}
        positions_3d = {name: self.geo_to_cartesian(c, c) for name, c in cities_data.items()}
        
        unvisited = names.copy()
        current_city = unvisited.pop(0)
        tour = [current_city]
        
        while unvisited:
            sig_current = signatures[current_city]
            best_next = min(unvisited, key=lambda city: np.linalg.norm(signatures[city] - sig_current))
            current_city = best_next
            unvisited.remove(current_city)
            tour.append(current_city)
            
        return tour, self._calculate_total_dist(tour, positions_3d)

    def _calculate_total_dist(self, tour, positions_3d):
        distance = 0.0
        for i in range(len(tour) - 1):
            p1, p2 = positions_3d[tour[i]], positions_3d[tour[i+1]]
            cos_omega = np.clip(np.dot(p1, p2) / (self.R ** 2), -1.0, 1.0)
            distance += self.R * np.arccos(cos_omega)
        return distance

def nearest_neighbor_market_solver(cities_data):
    solver_temp = MultiVortexTSP()
    positions_3d = {name: solver_temp.geo_to_cartesian(c, c) for name, c in cities_data.items()}
    unvisited = list(cities_data.keys())
    current_city = unvisited.pop(0)
    tour = [current_city]
    while unvisited:
        p_current = positions_3d[current_city]
        best_next = min(unvisited, key=lambda city: np.linalg.norm(positions_3d[city] - p_current))
        current_city = best_next
        unvisited.remove(current_city)
        tour.append(current_city)
    return tour, solver_temp._calculate_total_dist(tour, positions_3d)

if __name__ == "__main__":
    random.seed(100)
    villes_test = {f"Ville_{i}": (np.degrees(np.arcsin(random.uniform(-0.9, 0.9))), random.uniform(-180, 180)) for i in range(1, 201)}
    
    start_m = time.perf_counter()
    _, dist_market = nearest_neighbor_market_solver(villes_test)
    time_market = (time.perf_counter() - start_m) * 1000
    
    start_h = time.perf_counter()
    vortex_solver = MultiVortexTSP(v_aspiration=1.0, w_rotation=0.3)
    trajet_hosmv, dist_hosmv = vortex_solver.solve(villes_test)
    time_hosmv = (time.perf_counter() - start_h) * 1000
    
    print("="*60)
    print("      RAPPORT DE PERFORMANCE COMPARATIF (200 VILLES)      ")
    print("="*60)
    print(f"MÉTHODE Standard Marché (Voisin 3D) :\n  -> Temps : {time_market:.2f} ms\n  -> Distance : {dist_market:,.2f} km")
    print("-"*40)
    print(f"VOTRE MÉTHODE (HOSMV - 4 Vortex) :\n  -> Temps : {time_hosmv:.2f} ms\n  -> Distance : {dist_hosmv:,.2f} km")
    print("="*60)
    
    carte = folium.Map(location=, zoom_start=2)
    for name, (lat, lon) in villes_test.items():
        folium.CircleMarker([lat, lon], radius=4, color="blue", fill=True).add_to(carte)
    folium.PolyLine([villes_test[v] for v in trajet_hosmv], color="red", weight=2).add_to(carte)
    carte.save("trajectoire_vortex_200_villes.html")
