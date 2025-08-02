import matrixReader
from Dijkstra_Algorithm import Dijkstras_Algorithm
import edmondKarp

'''
Integrated Activity 2: 
Team: 
Santiago Moreno Lacalle Quintero
Rodrigo Rocha Rosales 
Fernando Emiliano Tavera Moreno
'''

def main():
    numberNeighboors = int(input("Please give the number of neighbours in the city: "))
    '''
    First part of the evidence: 
    Calculate the shortest path of the matrix. 
    Print the path with the arcs (A,B)
    '''
    graph = matrixReader.readTxt("network.txt",numberNeighboors)
    if graph :
        # We always start in Node 0, because it doesn't matter we will always have the same possible path.
        shortestPath = Dijkstras_Algorithm(graph, 0)
        matrixReader.printFiberneighboorhoods(shortestPath)
    else:
        print("The number of neighbors is not the same as the matrix: N*N")

    '''
    Second part of the evidence:
    Calculate the maximum information flow value of the initial and final node.
    print the initial and final node
    '''
    graph = matrixReader.readTxt("dataflow.txt",numberNeighboors)
    if graph :
        maxPathFlow = edmondKarp.edmonds_karp(graph,0,numberNeighboors - 1)
        print(f"Maximum information flow value from the {0} node to {numberNeighboors - 1}: {maxPathFlow}. ")


if __name__ == "__main__":
    main()