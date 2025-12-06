from copy import deepcopy

f = open('advent25.in')

lines = []
for line in f.readlines():
    lines.append(line.strip())

vertexMapping = {}
counter = 0

for line in lines:
    start, ends = line.split(': ')
    vs = [start] + ends.split(' ')
    for v in vs:
        if v not in vertexMapping:
            vertexMapping[v] = counter
            counter += 1

V = len(vertexMapping)
print('V', V)
graph = [[0]*(V+2) for i in range(V+2)]
for line in lines:
    start, ends = line.split(': ')
    ends = ends.split(' ')
    start = vertexMapping[start]
    for end in ends:
        end = vertexMapping[end]
        graph[start][end] = 1
        graph[end][start] = 1




# This class represents a directed graph
# using adjacency matrix representation
class Graph:

    def __init__(self, graph):
        self.graph = graph  # residual graph
        self.ROW = len(graph)

    '''Returns true if there is a path from source 's' to sink 't' in
    residual graph. Also fills parent[] to store the path '''

    def BFS(self, s, t, parent):

        # Mark all the vertices as not visited
        visited = [False]*(self.ROW)

        # Create a queue for BFS
        queue = []

        # Mark the source node as visited and enqueue it
        queue.append(s)
        visited[s] = True

         # Standard BFS Loop
        while queue:

            # Dequeue a vertex from queue and print it
            u = queue.pop(0)

            # Get all adjacent vertices of the dequeued vertex u
            # If a adjacent has not been visited, then mark it
            # visited and enqueue it
            for ind, val in enumerate(self.graph[u]):
                if visited[ind] == False and val > 0:
                      # If we find a connection to the sink node,
                    # then there is no point in BFS anymore
                    # We just have to set its parent and can return true
                    queue.append(ind)
                    visited[ind] = True
                    parent[ind] = u
                    if ind == t:
                        return True

        # We didn't reach sink in BFS starting
        # from source, so return false
        return False


    # Returns the maximum flow from s to t in the given graph
    def FordFulkerson(self, source, sink):

        # This array is filled by BFS and to store path
        parent = [-1]*(self.ROW)

        max_flow = 0 # There is no flow initially

        # Augment the flow while there is path from source to sink
        while self.BFS(source, sink, parent) :

            # Find minimum residual capacity of the edges along the
            # path filled by BFS. Or we can say find the maximum flow
            # through the path found.
            path_flow = float("Inf")
            s = sink
            while(s !=  source):
                path_flow = min (path_flow, self.graph[parent[s]][s])
                s = parent[s]

            # Add path flow to overall flow
            max_flow +=  path_flow

            # update residual capacities of the edges and reverse edges
            # along the path
            v = sink
            while(v !=  source):
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]

        return max_flow

    # Function for Depth first search
    # Traversal of the graph
    def dfs(self, graph,s,visited):
        visited[s]=True
        for i in range(len(graph)):
            if graph[s][i]>0 and not visited[i]:
                self.dfs(graph,i,visited)

    def getMinCut(self, source, oldGraph):
        visited=len(self.graph)*[False]
        self.dfs(self.graph,source,visited)
        # for i in range(self.ROW):
        #     for j in range(self.ROW):
        #         if self.graph[i][j] == 0 and oldGraph[i][j] > 0 and visited[i]:
        #             print(f'I think: {i} - {j}')
        numVisited = 0
        for i in range(V):
            if visited[i]:
                numVisited += 1
        return numVisited



# Create a graph given in the above diagram
# graph = [[0, 16, 13, 0, 0, 0],
#         [0, 0, 10, 12, 0, 0],
#         [0, 4, 0, 0, 14, 0],
#         [0, 0, 9, 0, 0, 20],
#         [0, 0, 0, 7, 0, 4],
#         [0, 0, 0, 0, 0, 0]]

def findMinCut(graph, source, sink, oldGraph):
    g = Graph(graph)
    flow = g.FordFulkerson(source, sink)
    print(flow)
    if flow == 3:
        visited = g.getMinCut(source, oldGraph)
        print('visited', visited)
        res = (visited) * (V-visited)
        print('res', res)
        return True

    return False

done = False
for i in range(V):
    for j in range(i+1, V):
        newGraph = deepcopy(graph)
        newGraph[V][i] = V
        newGraph[j][V+1] = V
        done = findMinCut(newGraph, V, V+1, graph)
        if done:
            break
    if done:
        break
