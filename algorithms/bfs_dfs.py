from collections import deque

class GraphSearch:
    def __init__(self, graph, start, goal):
        self.graph = graph
        self.start = start
        self.goal = goal

    def bfs(self):
        queue = deque([[self.start]])
        visited = set()

        while queue:
            path = queue.popleft()
            node = path[-1]

            if node == self.goal:
                return path

            if node not in visited:
                visited.add(node)
                for neighbor in self.graph.get(node, []):
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.append(new_path)

        return None

    def dfs(self):
        stack = [[self.start]]
        visited = set()

        while stack:
            path = stack.pop()
            node = path[-1]

            if node == self.goal:
                return path

            if node not in visited:
                visited.add(node)
                for neighbor in self.graph.get(node, []):
                    new_path = list(path)
                    new_path.append(neighbor)
                    stack.append(new_path)

        return None
