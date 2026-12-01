from .Position import Position
from .Body import Body
import heapq

# Classe que representa um nó do grafo
class Node:
    def __init__(self, id: int, position: Position):
        self.id = id
        self.position = position

# Classe que representa uma aresta do grafo
class Edge:
    def __init__(self, destiny: int, cost: int):
        self.destiny = destiny
        self.cost = cost

# Classe que representa um grafo e os algoritmos relacionados
class Graph:
    def __init__(self, node_count: int, max_node_list: int):
        self.MAX_NODE_DIST = max_node_list
        self.node_count = node_count
        self.edge_count = 0
        self.map = dict()
        self.adj = [[] for _ in range(node_count)]
        self.node_list = []
        self.mst_cost = 0

    # Calcula e retorna o custo da Minimum Spanning Tree do grafo
    def __calculate_mst_cost(self) -> None:
        visited = [False] * self.node_count
        for i in range(self.node_count):
            if visited[i]:
                continue
            pq = []
            heapq.heappush(pq, (0, i, i))
            while pq:
                w, u, v = heapq.heappop(pq)
                if visited[u]:
                    continue
                visited[u] = True
                if u != v:
                    self.mst_cost += w
                for edge in self.adj[u]:
                    v = edge.destiny
                    w = edge.cost
                    if not visited[v]:
                        heapq.heappush(pq, (w, v, u))

    # Monta a lista de adjacências do grafo
    def build_graph(self) -> None:
        for i in range(self.node_count - 1):
            for j in range(i + 1, self.node_count):
                u = self.node_list[i]
                v = self.node_list[j]
                dist = Position.dist(u.position, v.position)
                if dist <= self.MAX_NODE_DIST:
                    self.adj[i].append(Edge(v.id, dist))
                    self.adj[j].append(Edge(u.id, dist))
                    self.edge_count += 1
        self.__calculate_mst_cost()

    # Insere um corpo celeste para o contexto do grafo
    def insert(self, body: Body) -> None:
        node = Node(len(self.map), body.position)
        self.map[body.id] = node
        self.node_list.append(node)

    # Remove um nó do grafo
    def delete(self, key: str) -> None:
        self.node_count -= 1
        self.edge_count = 0
        new_map = dict()
        self.node_list = []
        for mkey, val in self.map.items():
            if mkey != key:
                node = Node(len(new_map), self.map[mkey].position)
                new_map[mkey] = node
                self.node_list.append(node)
        self.map = new_map
        self.adj = [[] for _ in range(self.node_count)]
        self.mst_cost = 0
        self.build_graph()

    # Calcula a menor distância entre dois nós
    def dijkstra(self, a: str, b: str) -> int:
        a = self.map[a].id
        b = self.map[b].id
        dist = [int(1e9) for _ in range(self.node_count)]
        visited = [False] * self.node_count
        pq = []
        dist[a] = 0
        heapq.heappush(pq, (0, a))
        while pq:
            u = heapq.heappop(pq)[1]
            if visited[u]:
                continue
            if u == b:
                return dist[b]
            visited[u] = True
            for edge in self.adj[u]:
                v = edge.destiny
                w = edge.cost
                if dist[v] > dist[u] + w:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))
        # Não existe caminho
        return None
