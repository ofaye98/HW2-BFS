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

    def bfs(self, graph: nx.Graph, start, end=None):
        """
        TODO: write a method that performs a breadth first traversal and pathfinding on graph G

        * If there's no end node input, return a list nodes with the order of BFS traversal
        * If there is an end node input and a path exists, return a list of nodes with the order of the shortest path
        * If there is an end node input and a path does not exist, return None

        """
        visited = [] # list to keep track of visited nodes
        queue = [] # list to store nodes in queue

        # add start nodes to both
        visited.append(start)
        queue.append(start)

        # handle edge case - no start node
        if start not in self.graph:
            print(f"Error: Start node '{start}' not found")
            return []
        
        # handle edge case - given an end node that does not exist in the graph
        if end is not None and end not in self.graph:
            print(f"Error: End node '{end}' not found")
            return []
        
        while queue:
            current_node = queue.popleft() # remove and return first element in the list
            if current_node not in visited: # check if visited
                visited.append(current_node) # mark this as visited
            if end and current_node == end: # if we reach the end node
                return nx.shortest_path(graph, start, end)# get the shortest path
            # explore neighbors
            for neighbor in self.graph.neighbors(current_node):
                if neighbor not in visited:
                    visited.append(neighbor) # mark this as visited
                    queue.append(neighbor) # need to place the next node in queue
        if end: # if no end node found
            return None
        return visited # if no end node is provided return list of nodes in order of bfs traversal




