'''
Functions to read and print information
Author: Santiago Moreno
creation/modification date: 20-Nov-2024
'''

'''
Important Notes:
The format that we will use for the files will be:
0,0,0,0;
End of the file will just be: 0,0,0,0
Every row will have its respective column.
'''

'''
Time Complexity: o(n)
Entry Values: The number of neighbors that are in the matrix. 
Return Value: The instance of the graph
'''

def createGraph(numberNeighborhood):
    graph = {}
    for i in range(numberNeighborhood):
        graph[i] = []
    return graph

'''
Time Complexity: o(n^2)
Entry Values: The file that we are using for the matrix and the number of neighbors that are in the matrix. 
Return Value: The graph with the data
'''

def readTxt(file,numberNeighborhood):
    dataSaver = createGraph(numberNeighborhood)
    with open(file, 'r') as file:
        data = file.read().strip()
        rows = data.split(";")
        if len(rows) != numberNeighborhood:
            return False
        for fromNode , row in enumerate(rows):
            for toNode,data in enumerate(row.split(',')):
                if int(data) != 0:
                    dataSaver[fromNode].append((toNode,int(data)))
    return dataSaver

'''
Time Complexity: o(n)
Entry Values: The path that a search algorithm takes. 
Return Value: void
'''

def printFiberneighboorhoods(path):
    connection = []
    for node, predecesor in path.items():
        if predecesor != None:
            connection.append((predecesor, node))
    for values in connection:
        print(f"The fiber connection / arc will be ({values[0]} and {values[1]})")
