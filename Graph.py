class AdjacencyMatrix:
    def __init__(self,n):
        self.matrix=[[float("inf") for _ in range(n)] for _ in range(n)]
        self.vertex_number=n
    def addEdge(self,a,b,w):
        if a<self.vertex_number and b<self.vertex_number:
            self.matrix[a][b]=w
        else:
            print("vertex number out of range")
class AdjacencyList:
    def __init__(self,n):
        self.matrix=[[] for _ in range(n)]
        self.vertex_number=n
    def addEdge(self,a,b,w):
        if a<self.vertex_number and b<self.vertex_number:
            self.matrix[a].append((b,w))
        else:
            print("vertex number out of range")
