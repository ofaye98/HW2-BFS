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
    traversal = g.bfs(start) # get traversal path

    # output traversal for mini data set
    print("\n tiny_network BFS traversal")
    print("\n start:", start)
    print("\n traversal:", traversal)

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
    data_path = Path(__file__).resolve().parents[1] # path to repo
    cit_net_path = data_path / "data" / "citation_network.adjlist" # path to citation network
    
    g = graph.Graph(str(cit_net_path))
    G = g.graph  # underlying networkx DiGraph

    assert G.number_of_nodes() > 0, "network provided should not be empty"

    start = next(iter(G.nodes)) # pick start node

    # test connected graph - if shortest path is returned
    reachable = list(nx.descendants(G, start)) # get list of reachable nodes from the start node
    if reachable:
        end = reachable[-1]  # get last reachable node in the list
        nx_shortest_path = nx.shortest_path(G, start, end) # get the shortest path using nx, to compare with mine
        shortest_path = g.bfs(start, end) # get shortest path from my bfs function
        # compare paths
        assert shortest_path == nx_shortest_path, "incorrect, returned path is not the shortest path"
    else:
        # if reachable is empty then pass
        pass

    # test unconnected graph
    reachable_set = {start} | nx.descendants(G, start) # get ground truth set of reachable nodes from start
    unreachable = [n for n in G.nodes if n not in reachable_set] # get list of unreachable nodes
    if unreachable:
        bad_end = unreachable[0] # get first unreachable node in the list
        # check if it returns None if we are given an unreachable end node
        assert g.bfs(start, bad_end) is None, "Should return None when no path exists"    

def test_edge_cases():
    """
    Test edge cases:
    - invalid start and end nodes
    - empty graph
    """
    data_path = Path(__file__).resolve().parents[1] # path to repo
    tiny_net_path = data_path / "data" / "tiny_network.adjlist" # path to tiny network
    
    g = graph.Graph(str(tiny_net_path))
    G = g.graph  # underlying networkx DiGraph

    # edge case - invalid start
    assert g.bfs("dis_node_aint_real") is None, "failed edge case - start node"

    # edge case - invalid end
    start = next(iter(G.nodes))
    assert g.bfs(start, "dis_node_aint_real") is None, "failed edge case - end node"

    # edge case - empty graph
    empty_path = data_path / "data" / "empty.adjlist"
    g_empty = graph.Graph(str(empty_path))
    G_empty = g_empty.graph

    assert g_empty.graph.number_of_nodes() == 0, "failed edge case - empty graph"

    assert g_empty.bfs("any_nodes_here_lol") is None, "failed edge case - empty graph"
    assert g_empty.bfs("any_nodes_here_lol", "ig_none") is None, "failed edge case - empty graph"

def test_raise_exception():
    """
    Test this fail: raise an exception when trying to initialize a graph with a missing file
    """
    data_path = Path(__file__).resolve().parents[1] # path to repo
    missing_path = data_path / "data" / "this_file_is_missing.adjlist" 
    with pytest.raises(FileNotFoundError):
        graph.Graph(str(missing_path))
