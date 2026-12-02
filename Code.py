class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for _ in range(V)]

    
    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)
        
   
    def neighbors(self, u):
        return self.adj[u]

    
    def printGraph(self):
        print("Adjacency List:")
        for u in range(self.V):
            print(u, ":", self.adj[u])

    
    def dfsFrom(self, start):
        visited = [False] * self.V
        print("Recursive DFS:")
        self.dfsHelper(start, visited)
        print()

    def dfsHelper(self, u, visited):
        visited[u] = True
        print(u, end=" ")

        for v in self.neighbors(u):
            if not visited[v]:
                self.dfsHelper(v, visited)

  
    def iterativeDFS(self, start):
        visited = [False] * self.V
        stack = [start]

        print("Iterative DFS:")

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

           
            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    # Part 5: BFS
    def bfs(self, start):
        visited = [False] * self.V
        distance = [-1] * self.V
        parent = [-1] * self.V

        queue = [start]
        visited[start] = True
        distance[start] = 0

        print("BFS:")

        while queue:
            u = queue.pop(0)
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        print("Distance:", distance)
        print("Parent:", parent)



g = Graph(6)


g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 3)
g.addEdge(1, 4)
g.addEdge(2, 5)

g.printGraph()
print()

g.dfsFrom(0)
g.iterativeDFS(0)
g.bfs(0)