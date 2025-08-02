'''
Implementation of Dijkstras Algorithm.
Author: Santiago Moreno
creation/modification date: 20-Nov-2024
'''
'''
Time Complexity: o(n^2 + n)
Entry Values: The graph and the startingNode we want to reach.
Return Value: The shortest possible path.
'''
def Dijkstras_Algorithm(graph,startingNode):
    #Class 1. Those vertices for which the minimum distance
    #from vertex 1 has been calculated. A value is assigned to each vertex.
    #Class 2. Those vertices left to be examined.
    # They have a value that represents the shortest distance known at that moment.
    class_1 = {startingNode: 0}
    class_2 = {}
    for node in graph:
        if node != startingNode:
            class_2[node] = float('inf')
    succesor = {startingNode: None, }

    pivot = startingNode
    while class_2:
        #As we are stating de pivot before, the order will be switched, first step 2 then change pivot
        for node,distance in graph[pivot]:
            if node in class_2:
                new_distance = class_1[pivot] + distance
                if new_distance < class_2[node]:
                    class_2[node] = new_distance
                    succesor[node] = pivot

        prevDist = float("inf")
        nextPivot = None

        for node,distance in class_2.items():
            if distance < prevDist:
                prevDist = distance
                nextPivot = node

        if nextPivot != None:
            class_1[nextPivot] = class_2.pop(nextPivot)
            pivot = nextPivot
    return succesor
