from collections import deque # for optimized performance https://stackoverflow.com/questions/77539424/breadth-first-search-bfs-in-python-for-path-traversed-and-shortest-path-taken#comment140949783_77539683
import networkx as nx

class Graph:
    """
    Class to contain a graph and your bfs function
    
    You may add any functions you deem necessary to the class
    """
    def __init__(self, filename: str):
        """
        Initialization of graph object 
        """
        self.graph = nx.read_adjlist(filename, create_using=nx.DiGraph, delimiter=";")

    def bfs(self, start, end=None):
        """
        TO DO: write a method that performs a breadth first traversal and pathfinding on graph G

        * If there's no end node input, return a list nodes with the order of BFS traversal
        * If there is an end node input and a path exists, return a list of nodes with the order of the shortest path
        * If there is an end node input and a path does not exist, return None

        """
        # handle edge case - empty graph
        if self.graph.number_of_nodes() == 0:
            print(f"Error: Graph is empty")
            return None
        # handle edge case - unconnected graph
            # already handled when we explore neighbors (only explore ones we can reach)
            # also handled at the end (if end is not None)
        # handle edge case - no start node
        if start not in self.graph:
            print(f"Error: Start node '{start}' not found")
            return None
        # handle edge case - given an end node that does not exist in the graph
        if end is not None and end not in self.graph:
            print(f"Error: End node '{end}' not found")
            return None
        # handle edge case - given an end node that is the same as the start node
        if end is not None and start == end:
            return [start]

        visited = set() # use a set to avoid keeping duplicates
        queue = deque([start]) # deque object to store nodes that have been visited but neighbors not explored 
        visited.add(start)

        traversal = [] # for storing traversal order
        parent = {start:None} # for storing shortest path
        
        while queue:
            current_node = queue.popleft() # remove and return oldest node in the queue
            traversal.append(current_node) # track this traversal order
            # given an end node and we reach it, get shortest path
            if end is not None and current_node == end:
                path = [] # for reconstructing path
                while current_node is not None: 
                    path.append(current_node)
                    current_node = parent[current_node]
                return path[::-1] # path was originally built from end to start, need to reverse
            # explore neighbors
            for neighbor in self.graph.neighbors(current_node):
                if neighbor not in visited:
                    visited.add(neighbor) # mark this as visited
                    parent[neighbor] = current_node # record how we reached this neighbor
                    queue.append(neighbor) # add neighbor to end of queue

        if end is not None: # user requested a path
            return None # if end node is provided and no path exists, return None
        
        return traversal # if no end node is provided, return traversal 