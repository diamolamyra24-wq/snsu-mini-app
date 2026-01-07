import heapq

# ---------- Romania Map Graph (step costs in km) ----------
romania_map = {
    'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
    'Zerind': {'Arad': 75, 'Oradea': 71},
    'Oradea': {'Zerind': 71, 'Sibiu': 151},
    'Timisoara': {'Arad': 118, 'Lugoj': 111},
    'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
    'Mehadia': {'Lugoj': 70, 'Dobreta': 75},
    'Dobreta': {'Mehadia': 75, 'Craiova': 120},
    'Craiova': {'Dobreta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
    'Sibiu': {'Arad': 140, 'Oradea': 151, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
    'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucharest': 101},
    'Bucharest': {'Fagaras': 211, 'Pitesti': 101, 'Giurgiu': 90, 'Urziceni': 85},
    'Giurgiu': {'Bucharest': 90},
    'Urziceni': {'Bucharest': 85, 'Vaslui': 142, 'Hirsova': 98},
    'Hirsova': {'Urziceni': 98, 'Eforie': 86},
    'Eforie': {'Hirsova': 86},
    'Vaslui': {'Urziceni': 142, 'Iasi': 92},
    'Iasi': {'Vaslui': 92, 'Neamt': 87},
    'Neamt': {'Iasi': 87}
}

# ---------- Straight-line (heuristic) distances to Bucharest ----------
h = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Dobreta': 242, 'Eforie': 161,
    'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151, 'Iasi': 226, 'Lugoj': 244,
    'Mehadia': 241, 'Neamt': 234, 'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193,
    'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80, 'Vaslui': 199, 'Zerind': 374
}


# ---------- Helper: Reconstruct Path ----------
def reconstruct_path(path, start, goal):
    node = goal
    route = [node]
    total_cost = 0
    while node != start:
        prev = path[node]
        total_cost += romania_map[prev][node]
        node = prev
        route.append(node)
    route.reverse()
    return route, total_cost


# ---------- Greedy Best-First Search ----------
def greedy_best_first(start, goal):
    frontier = [(h[start], start)]
    visited = set()
    path = {}

    while frontier:
        _, current = heapq.heappop(frontier)
        if current == goal:
            return reconstruct_path(path, start, goal)
        visited.add(current)
        for neighbor in romania_map[current]:
            if neighbor not in visited:
                path[neighbor] = current
                heapq.heappush(frontier, (h[neighbor], neighbor))
    return None, None


# ---------- A* Search ----------
def a_star(start, goal):
    frontier = [(h[start], start)]
    g_cost = {start: 0}
    path = {}

    while frontier:
        _, current = heapq.heappop(frontier)
        if current == goal:
            return reconstruct_path(path, start, goal)
        for neighbor, cost in romania_map[current].items():
            new_cost = g_cost[current] + cost
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f_cost = new_cost + h[neighbor]
                path[neighbor] = current
                heapq.heappush(frontier, (f_cost, neighbor))
    return None, None


# ---------- Main Program ----------
def main():
    print("🚗 Romania Route Finder")
    print("=======================")
    print("Choose search algorithm:")
    print("1 - Greedy Best-First Search")
    print("2 - A* Search")

    choice = input("Enter your choice (1 or 2): ").strip()
    start = input("Enter start city: ").strip().title()
    goal = input("Enter goal city: ").strip().title()

    if start not in romania_map or goal not in romania_map:
        print("\n❌ Invalid city name. Please check spelling and try again.")
        return

    if choice == '1':
        print("\nRunning Greedy Best-First Search...")
        path, cost = greedy_best_first(start, goal)
    elif choice == '2':
        print("\nRunning A* Search...")
        path, cost = a_star(start, goal)
    else:
        print("\n❌ Invalid choice. Please enter 1 or 2.")
        return

    if path:
        print("\n✅ Path found:")
        print(" -> ".join(path))
        print(f"🛣️  Total distance: {cost} km")
    else:
        print("\n⚠️  No path found between the given cities.")


# ---------- Run Program ----------
if __name__ == "__main__":
    main()
