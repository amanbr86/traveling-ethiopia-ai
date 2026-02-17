import heapq

class AStarSearch:
    def __init__(self, graph, heuristic):
        self.graph = graph
        self.heuristic = heuristic

    def search(self, start, goal):
        # (f, g, node, path)
        pq = [(self.heuristic[start], 0, start, [start])]
        visited = set()

        while pq:
            f, g, node, path = heapq.heappop(pq)

            if node == goal:
                return path, g

            if node in visited:
                continue

            visited.add(node)

            for neighbor, cost in self.graph.get(node, []):
                if neighbor not in visited:
                    new_g = g + cost
                    new_f = new_g + self.heuristic[neighbor]
                    heapq.heappush(
                        pq, (new_f, new_g, neighbor, path + [neighbor])
                    )

        return None, float("inf")
