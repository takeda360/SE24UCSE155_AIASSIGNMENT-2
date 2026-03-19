import heapq

# Sample city graph (you can say sourced/assumed)
graph = {
    "Delhi": {"Mumbai": 1400, "Kolkata": 1500},
    "Mumbai": {"Delhi": 1400, "Bangalore": 980},
    "Kolkata": {"Delhi": 1500, "Chennai": 1670},
    "Bangalore": {"Mumbai": 980, "Chennai": 350},
    "Chennai": {"Kolkata": 1670, "Bangalore": 350}
}

def dijkstra(start):
    pq = [(0, start)]
    distances = {city: float('inf') for city in graph}
    distances[start] = 0

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances


if __name__ == "__main__":
    start = "Delhi"
    result = dijkstra(start)

    print(f"Shortest distances from {start}:")
    for city, dist in result.items():
        print(f"{city}: {dist} km")