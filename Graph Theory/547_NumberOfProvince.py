####
# https://leetcode.com/problems/number-of-provinces/?envType=study-plan-v2&envId=graph-theory
# Solved in a 7ms runtime - beats 56,20% of people
# Memory is 19.08Mb - beats 58,28% of people
####

def findCircleNum(isConnected: list[list[int]]) -> int:
    n = len(isConnected)
    unvisited_nodes = [i for i in range(n)]
    components = [] # Contient chaque composante

    while unvisited_nodes:
        current_node = unvisited_nodes.pop()
        visited_node = [current_node]
        current_row = isConnected[current_node]

        # Getting adjacent nodes
        adjacency_nodes = []
        for nodeId, neighbor in enumerate(current_row):
            if neighbor == 1 and nodeId != current_node:
                adjacency_nodes.append(nodeId)

        while adjacency_nodes:
            current_node = adjacency_nodes.pop()
            visited_node.append(current_node)
            unvisited_nodes.remove(current_node)
            current_row = isConnected[current_node]

            for nodeId, neighbor in enumerate(current_row):
                if neighbor == 1 and nodeId not in visited_node and nodeId not in adjacency_nodes:
                    adjacency_nodes.append(nodeId)

        components.append(visited_node)

    return len(components)


initialMatrix = [[1,1,1],[1,1,1],[1,1,1]]

print(findCircleNum(initialMatrix))