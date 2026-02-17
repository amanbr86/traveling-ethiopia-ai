class MiniMaxSearch:
    def __init__(self, tree, utilities):
        self.tree = tree
        self.utilities = utilities

    def minimax(self, node, maximizing=True):
        if node in self.utilities:
            return self.utilities[node], [node]
        if maximizing:
            max_value = float('-inf')
            best_path = []
            for child in self.tree.get(node, []):
                value, path = self.minimax(child, False)
                if value > max_value:
                    max_value = value
                    best_path = [node] + path
            return max_value, best_path
        else:
            min_value = float('inf')
            best_path = []
            for child in self.tree.get(node, []):
                value, path = self.minimax(child, True)
                if value < min_value:
                    min_value = value
                    best_path = [node] + path
            return min_value, best_path