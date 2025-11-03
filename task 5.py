import numpy as np
from numpy import inf

# Distance matrix (in minutes)
d = np.array([
    [0, 10, 12, 11, 14],
    [10, 0, 13, 15, 8],
    [12, 13, 0, 9, 14],
    [11, 15, 9, 0, 16],
    [14, 8, 14, 16, 0]
])

# Parameters
iteration = 100
n_ants = 5
n_citys = 5
m = n_ants
n = n_citys
e = 0.5     # Evaporation rate
alpha = 1   # Influence of pheromone
beta = 2    # Influence of visibility

# --- Visibility (1/distance) ---
d_safe = np.where(d == 0, np.inf, d)
visibility = 1 / d_safe
visibility[visibility == inf] = 0

# --- Initialize pheromone matrix ---
pheromone = 0.1 * np.ones((n, n))

# --- Initialize routes matrix ---
rute = np.ones((m, n + 1))

# --- ACO main loop ---
for ite in range(iteration):
    rute[:, 0] = 1  # All ants start at city 1

    for i in range(m):
        temp_visibility = np.array(visibility)

        for j in range(n - 1):
            cur_loc = int(rute[i, j] - 1)
            temp_visibility[:, cur_loc] = 0

            # Probabilistic city selection
            p_feature = np.power(pheromone[cur_loc, :], alpha)
            v_feature = np.power(temp_visibility[cur_loc, :], beta)
            combine_feature = p_feature * v_feature
            total = np.sum(combine_feature)
            probs = combine_feature / total

            cum_prob = np.cumsum(probs)
            r = np.random.random_sample()
            city = np.nonzero(cum_prob > r)[0][0] + 1

            # Assign selected city
            rute[i, j + 1] = city

        # Find the remaining unvisited city
        visited = list(rute[i, :-1].astype(int))
        left = list(set(range(1, n + 1)) - set(visited))
        if left:
            rute[i, -1] = left[0]
        else:
            rute[i, -1] = 1  # Return to start if none left

    # Compute distance for each route
    rute_opt = np.array(rute)
    dist_cost = np.zeros((m, 1))

    for i in range(m):
        s = 0
        for j in range(n - 1):
            a, b = int(rute_opt[i, j]) - 1, int(rute_opt[i, j + 1]) - 1
            s += d[a, b]
        # Return to starting city
        s += d[int(rute_opt[i, -1]) - 1, 0]
        dist_cost[i] = s

    # Find best route this iteration
    dist_min_loc = np.argmin(dist_cost)
    dist_min_cost = dist_cost[dist_min_loc].item()
    best_route = rute[dist_min_loc, :]

    # --- Update pheromone matrix ---
    pheromone = (1 - e) * pheromone
    for i in range(m):
        for j in range(n - 1):
            a = int(rute_opt[i, j]) - 1
            b = int(rute_opt[i, j + 1]) - 1
            pheromone[a, b] += 1 / dist_cost[i].item()

# --- Final Output ---
print("Task 5: Implementation of Ant Colony Optimization to Optimize Ride-Sharing Trip Duration using Python.\n")
print("Final Routes of all Ants:")
print(rute_opt)
print("\nBest Route (Ride-Sharing Path):", best_route)
print("Optimal Trip Duration (minutes):", int(dist_min_cost))
