import heapq
from collections import deque
import itertools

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
                    heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))
        return None, float('inf')

class CustomizedUCS:
    def __init__(self, graph):
        self.graph = graph
        self.ucs = UniformCostSearch(graph)

    def find_tour(self, start, goals):
        min_cost = float('inf')
        best_order = None
        best_path = None
        for perm in itertools.permutations(goals):
            order = [start] + list(perm)
            cost = 0
            path = []
            valid = True
            for i in range(len(order) - 1):
                p, c = self.ucs.search(order[i], order[i+1])
                if p is None:
                    valid = False
                    break
                cost += c
                path += p[:-1]
            if not valid:
                continue
            path += [order[-1]]
            if cost < min_cost:
                min_cost = cost
                best_order = order
                best_path = path
        return best_path, min_cost