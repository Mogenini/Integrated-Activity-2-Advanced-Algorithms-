from collections import deque

'''
Implementation of edmondKarp algorithm
Author:Santiago Moreno
creation/modification date: 20-Nov-2024
'''

'''
Time Complexity: o(n)
Entry Values: The graph, the startingNode we want to reach and the endingNode.
Return Value: bool if it found or not the node and a path to find the final Node.
'''
def bfs(graph, startingNode, endingNode):
    parent = {}
    queue = deque()
    visited = set()
    queue.append(startingNode)
    visited.add(startingNode)
    parent[startingNode] = None

    while queue:
        current = queue.popleft()
        for neighbor, capacity in graph[current]:
            if neighbor not in visited and capacity > 0:
                queue.append(neighbor)
                visited.add(neighbor)
                parent[neighbor] = current
                if neighbor == endingNode:
                    return True, parent
    return False, parent

'''
Time Complexity: o(n^2 * n)
Entry Values: The graph the startingNode and the ending Node.
Return Value: The maximum flow possible .
'''

'''
References Used to understand and investigate edmonds_Karp algorithm: 
https://www.linkedin.com/pulse/understanding-maximum-flow-algorithms-naveen-kumar-p2elc. 

Main reference of where the code was obtained is from: 
https://www.w3schools.com/dsa/dsa_algo_graphs_edmondskarp.php#:~:text=The%20Edmonds%2DKarp%20algorithm%20works,as%20possible%20through%20that%20path.
'''
def edmonds_karp(graph, startingNode, endingNode):
    maxFlow = 0
    found, parent = bfs(graph, startingNode, endingNode)
    while found:
        path_flow = float('Inf')
        currentNode = endingNode

        while currentNode != startingNode:
            path_flow = min(path_flow, dict(graph[parent[currentNode]])[currentNode])
            currentNode = parent[currentNode]

        v = endingNode
        while v != startingNode:
            u = parent[v]
            for i in range(len(graph[u])):
                if graph[u][i][0] == v:
                    graph[u][i] = (v, graph[u][i][1] - path_flow)
            for i in range(len(graph[v])):
                if graph[v][i][0] == u:
                    graph[v][i] = (u, graph[v][i][1] + path_flow)
            v = parent[v]

        maxFlow += path_flow
        found, parent = bfs(graph, startingNode, endingNode)

    return maxFlow








