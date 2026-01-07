import heapq

# ---------- Romania Map Graph (step costs in km) ----------
romania_map = {
    'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
    'Zerind': {'Arad': 75, 'Oradea': 71},
    'Oradea': {'Zerind': 71, 'Sibiu': 151},
    'Timisoara': {'Arad': 118, 'Lugoj': 111},
    'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
    'Mehadia': {'Lugoj': 70, 'Drobeta': 75},
    'Drobeta': {'Mehadia': 75, 'Craiova': 120},
    'Craiova': {'Drobeta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
    'Sibiu': {'Arad': 140, 'Oradea': 151, 'Rimnicu Vilcea': 80, 'Fagaras': 99},
    'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucharest': 101},
    'Bucharest': {'Fagaras': 211, 'Pitesti': 101, 'Giurgiu': 90, 'Urziceni': 85},
    'Giurgiu': {'Bucharest': 90},
    'Urziceni': {'Bucharest': 85, 'Hirsova': 98, 'Vaslui': 142},
    'Hirsova': {'Urziceni': 98, 'Eforie': 86},
    'Eforie': {'Hirsova': 86},
    'Vaslui': {'Urziceni': 142, 'Iasi': 92},
    'Iasi': {'Vaslui': 92, 'Neamt': 87},
    'Neamt': {'Iasi': 87}
}

# ---------- Heuristic values (straight-line distance to Bucharest) ----------
heuristic = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242,
    'Eforie': 161, 'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151,
    'Iasi': 226, 'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234,
    'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193,
    'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80,
    'Vaslui': 199, 'Zerind': 374
}


# ---------- Greedy Best-First Search ----------
def greedy_best_first_search(start, goal):
    visited = set()
    queue = [(heuristic[start], start, [start])]

    while queue:
        _, city, path = heapq.heappop(queue)
        if city == goal:
            return path
        if city not in visited:
            visited.add(city)
            for neighbor in romania_map[city]:
                if neighbor not in visited:
                    heapq.heappush(queue, (heuristic[neighbor], neighbor, path + [neighbor]))
    return None


# ---------- A* Search ----------
def a_star_search(start, goal):
    visited = set()
    queue = [(heuristic[start], 0, start, [start])]  # (f = g+h, g, node, path)

    while queue:
        f, g, city, path = heapq.heappop(queue)
        if city == goal:
            return path, g
        if city not in visited:
            visited.add(city)
            for neighbor, cost in romania_map[city].items():
                if neighbor not in visited:
                    g_new = g + cost
                    f_new = g_new + heuristic[neighbor]
                    heapq.heappush(queue, (f_new, g_new, neighbor, path + [neighbor]))
    return None, float('inf')


# ---------- MAIN PROGRAM ----------
def main():
    print("==============================================")
    print("      ROMANIA ROUTE FINDER (AI Search)        ")
    print("==============================================\n")
    print("Available cities:")
    print(", ".join(sorted(romania_map.keys())))
    print("\nChoose the search algorithm:")
    print("1. Greedy Best-First Search")
    print("2. A* (A Star) Search")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    start = input("\nEnter start city: ").strip().title()
    goal = input("Enter goal city: ").strip().title()

    if start not in romania_map or goal not in romania_map:
        print("\n❌ Invalid city name! Please choose from the list above.")
        return

    print("\n----------------------------------------------")
    print(f"Searching for best path from {start} to {goal}...\n")

    if choice == '1':
        path = greedy_best_first_search(start, goal)
        if path:
            print("🔍 Greedy Best-First Search Result:")
            print(" → ".join(path))
        else:
            print("❌ No path found.")
    elif choice == '2':
        path, cost = a_star_search(start, goal)
        if path:
            print("🚀 A* Search Result:")
            print(" → ".join(path))
            print(f"Total cost: {cost} km")
        else:
            print("❌ No path found.")
    else:
        print("\n❌ Invalid choice. Please run again and select 1 or 2.")

    print("----------------------------------------------")


# ---------- Run program ----------
if __name__ == "__main__":
    main()
