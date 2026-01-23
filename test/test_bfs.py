# write tests for bfs
import pytest
from search import graph
from pathlib import Path # used to load test networks from data folder
import networkx as nx

def test_bfs_traversal():
    """
    TODO: Write your unit test for a breadth-first
    traversal here. Create an instance of your Graph class 
    using the 'tiny_network.adjlist' file and assert 
    that all nodes are being traversed (ie. returns 
    the right number of nodes, in the right order, etc.)
    """
    data_path = Path(__file__).resolve().parents[1] # path to repo
    tiny_net_path = data_path / "data" / "tiny_network.adjlist" # path to tiny network
    
    g = graph.Graph(str(tiny_net_path))
    G = g.graph  # underlying networkx DiGraph

    assert G.number_of_nodes() > 0, "network provided should not be empty"

    start = next(iter(G.nodes)) # pick start node

    # check node count
    reachable_nodes = {start} | nx.descendants(G, start) # get all reachable nodes
    assert len(traversal) == len(reachable_nodes), "bfs traversal should visit all reachable nodes exactly once"

    # check if in the right order
    nx_traversal = [start] + [v for _, v in nx.bfs_edges(G, start)] # get traversal from nx to compare with my function
    traversal = g.bfs(start) # get traversal from my function
    assert traversal == nx_traversal, "traversal order does not match nx bfs order"

    # check for duplicates
    assert len(traversal) == len(set(traversal)), "traversal should not contain duplicates"

def test_bfs():
    """
    TODO: Write your unit test for your breadth-first 
    search here. You should generate an instance of a Graph
    class using the 'citation_network.adjlist' file 
    and assert that nodes that are connected return 
    a (shortest) path between them.
    
    Include an additional test for nodes that are not connected 
    which should return None. 
    """
    pass

# %%