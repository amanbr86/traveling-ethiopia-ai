import heapq

class UniformCostSearch:
    def __init__(self, graph):
        self.graph = graph

    def search(self, start, goal):
        pq = [(0, start, [start])]
        visited = set()

        while pq:
            cost, node, path = heapq.heappop(pq)

            if node == goal:
                return path, cost

            if node not in visited:
                visited.add(node)
                for neighbor, weight in self.graph.get(node, []):
                    heapq.heappush(
                        pq, (cost + weight, neighbor, path + [neighbor])
                    )

        return None
