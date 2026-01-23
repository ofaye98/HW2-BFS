# Assignment 2
Breadth-first search

# Description of methods
For coding bfs function:
I used this webpage to better understand BFS. This page also helped me the most when trying to code the shortest path portion:
https://www.datacamp.com/tutorial/breadth-first-search-in-python

I used this stackoverflow page to get help with getting traversal path
https://stackoverflow.com/questions/77539424/breadth-first-search-bfs-in-python-for-path-traversed-and-shortest-path-taken 

Also used these videos to understand basic concepts of BFS:
https://www.youtube.com/watch?v=xlVX7dXLS64
https://www.youtube.com/watch?v=HZ5YTanv5QE

For coding the unit tests:
Used this page to learn how to get traversal from networkx (for comparison purposed):
https://networkx.org/documentation/networkx-2.2/reference/algorithms/generated/networkx.algorithms.traversal.breadth_first_search.bfs_edges.html 

I used the networkx documentation page (https://networkx.org/documentation/networkx-2.2/index.html) in general when calling certain functions such as: nx.descendants(), nx.bfs_edges(), nx.shortest_path(). These functions were helpful mostly for checking if my bfs function correctly returned all nodes when traversing, and the shortest path when given an end node.

# Grading

## Code (6 points)
* Breadth-first traversal works correctly (3)
* Traces the path from one faculty to another (2)
* Handles edge cases (1)

## Unit tests (3 points)
* Output traversal for mini data set (1)
* Tests for at least two possible edge cases (1)
* Correctly uses exceptions (1)

## Style (1 points)
* Readable code with clear comments and method descriptions
* Updated README with description of your methods

