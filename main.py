#Quesion Number 1  bfs and dfs

from graphs.figure1_graph import graph
from algorithms.bfs_dfs import GraphSearch

search = GraphSearch(graph, "Addis Ababa", "Lalibela")

print("BFS Path:", search.bfs())
print("DFS Path:", search.dfs())

#Quesion number 2 ucs

from graphs.figure2_graph import graph
from algorithms.uniform_cost import UniformCostSearch
ucs = UniformCostSearch(graph)
path, cost = ucs.search("Addis Ababa", "Lalibela")
print("UCS Path:", path)
print("Total Cost:", cost)


# Question 2.3 Customized UCS
from graphs.figure2_graph import graph
from algorithms.custom_ucs import CustomizedUCS
goals = ["Axum", "Gondar", "Lalibela", "Babile", "Jimma", "Bale", "Sof Oumer", "Arba Minch"]
custom_ucs = CustomizedUCS(graph)
path, cost = custom_ucs.find_tour("Addis Ababa", goals)
print("Customized UCS Tour Path:", path)
print("Total Tour Cost:", cost)
  

#qustion number 3 A* 

from graphs.figure3_graph import graph, heuristic
from algorithms.astar import AStarSearch

astar = AStarSearch(graph, heuristic)
path, cost = astar.search("Addis Ababa", "Moyale")

print("A* Path:", path)
print("Total Cost:", cost)


# Question number 4 MiniMax
from graphs.figure4_graph import tree, utilities
from algorithms.minimax import MiniMaxSearch
minimax = MiniMaxSearch(tree, utilities)
value, path = minimax.minimax("Addis Ababa", True)
print("MiniMax Best Value:", value)
print("Path to Best Destination:", path)





