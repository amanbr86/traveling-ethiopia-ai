# Undirected graph for Figure 5 (relaxed search problem)
# Connections extracted from the image: Addis Ababa as central, branches to west (Jimma, etc.), south (Arba Minch, etc.), east (Harar, etc.)
graph = {
    "Addis Ababa": ["Ambo", "Adama", "Debre Birhan", "Matahara"],
    "Ambo": ["Addis Ababa", "Nekemte"],
    "Nekemte": ["Ambo", "Bedele", "Gimbie"],
    "Bedele": ["Nekemte", "Jimma"],
    "Gimbie": ["Nekemte", "Dembi Dollo"],
    "Dembi Dollo": ["Gimbie", "Gambela"],
    "Gambela": ["Dembi Dollo", "Gore"],
    "Gore": ["Gambela"],
    "Debre Birhan": ["Addis Ababa", "Debre Sina"],
    "Debre Sina": ["Debre Birhan", "Ankober"],
    "Ankober": ["Debre Sina"],
    "Adama": ["Addis Ababa", "Assella"],
    "Assella": ["Adama", "Asasa"],
    "Asasa": ["Assella", "Dodolla"],
    "Dodolla": ["Asasa", "Bale"],
    "Bale": ["Dodolla", "Goba", "Robe"],
    "Goba": ["Bale", "Sof Oumer"],
    "Sof Oumer": ["Goba"],
    "Robe": ["Bale"],
    "Matahara": ["Addis Ababa", "Awash"],
    "Awash": ["Matahara", "Chiro"],
    "Chiro": ["Awash", "Dire Dawa"],
    "Dire Dawa": ["Chiro", "Harar"],
    "Harar": ["Dire Dawa", "Babile"],
    "Babile": ["Harar", "Jijiga"],
    "Jijiga": ["Babile", "Dega Habur"],
    "Dega Habur": ["Jijiga", "Kebri Dehar"],
    "Kebri Dehar": ["Dega Habur", "Gode"],
    "Gode": ["Kebri Dehar", "Dollo"],
    "Dollo": ["Gode"],
    "Jimma": ["Bedele", "Bonga", "Hossana"],
    "Bonga": ["Jimma", "Dawro", "Mezan Teferi"],
    "Mezan Teferi": ["Bonga", "Tepi"],
    "Tepi": ["Mezan Teferi"],
    "Hossana": ["Jimma", "Worabe", "Wolaita Sodo"],
    "Worabe": ["Hossana", "Buta Jirra"],
    "Buta Jirra": ["Worabe", "Batu"],
    "Batu": ["Buta Jirra", "Shashemene"],
    "Shashemene": ["Batu", "Hawassa"],
    "Hawassa": ["Shashemene", "Dilla"],
    "Dilla": ["Hawassa", "Arba Minch"],
    "Arba Minch": ["Dilla", "Konso"],
    "Konso": ["Arba Minch", "Bule Hora"],
    "Bule Hora": ["Konso", "Yabello"],
    "Yabello": ["Bule Hora", "Moyale"],
    "Moyale": ["Yabello"],
    "Wolaita Sodo": ["Hossana", "Dawro", "Arba Minch"],
    "Dawro": ["Wolaita Sodo", "Bonga"]
}

# Make it undirected by ensuring bidirectional links (run this in your main.py if needed to symmetrize)
for node in list(graph.keys()):
    for neighbor in graph[node]:
        if node not in graph.get(neighbor, []):
            graph[neighbor] = graph.get(neighbor, []) + [node]